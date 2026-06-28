PACKAGE_NAME := contract-wisor-python
CURRENT_DIR := $(shell pwd)
ARCH := $(shell uname -m)

.PHONY:
install-mise:
	curl https://mise.run | sh
	# run this: echo "eval \"\$(/home/cs/.local/bin/mise activate bash)\"" >> ~/.bashrc

.PHONY:
install-python:
	mise use python@3.9 && mise use poetry && poetry env use <<< which python
	

.PHONY:
microk8s-config:
	microk8s config > "$HOME/.kube/config"

.PHONY:
kubectl-install:
	sudo snap install kubectl --classic

.PHONY:
helm-install:
	sudo snap install helm --classic

.PHONY:
insecure-registries:
	echo '{"insecure-registries": ["localhost:32000"]}' | sudo tee /etc/docker/daemon.json

	
.PHONY:
kube-dash:
	microk8s enable dashboard
	microk8s kubectl create token default
	microk8s kubectl port-forward -n kube-system service/kubernetes-dashboard 10443:443
	
.PHONY:
kube-addons:
	kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.1.0/standard-install.yaml
	microk8s enable dns
	microk8s enable registry
	microk8s enable ingress

.PHONY:
kube-clean-failed:
	kubectl get pods --all-namespaces | grep Evicted | awk '{print $2 " --namespace=" $1}' | xargs kubectl delete pod

.PHONY:
docker-image:
	docker build -t localhost:32000/cw/ai .

.PHONY:
docker-push:
	docker push localhost:32000/cw/ai

.PHONY:
kube-apply-local-dev:
	kubectl apply -f kubernetes/cwapi-k8s/namespace.yml
	kubectl apply -f kubernetes/cwapi-k8s/cwapi-postgresql.yml
	kubectl apply -f kubernetes/cwapi-k8s/cwapi-temporal.yml
	kubectl apply -f kubernetes/cwapi-k8s/cwapi-pgadmin.configmap.yml
	kubectl apply -f kubernetes/cwapi-k8s/cwapi-service-local.yml
	kubectl apply -f kubernetes/cwapi-k8s/cwapi-pgadmin.yml
	kubectl apply -f kubernetes/cwai-k8s/cwai-secret.yaml
	kubectl apply -f kubernetes/cwai-k8s/cwai-chroma.yml
	kubectl apply -f kubernetes/cwai-k8s/cwai-deployment.yml
	kubectl apply -f kubernetes/cwai-k8s/cwai-service.yml
	kubectl apply -f kubernetes/cwui-k8s/cwui-deployment.yml
	kubectl apply -f kubernetes/cwui-k8s/cwui-service.yml
	kubectl apply -f kubernetes/cwui-k8s/ingress.yaml

.PHONY:
kube-apply-cs-test:
	kubectl apply -f kubernetes/namespaces/cw-cs-test/namespace.yml
	kubectl apply -f kubernetes/namespaces/cw-cs-test/cwai-configmap.yaml
	kubectl apply -f kubernetes/namespaces/cw-cs-test/cwai-secret.yaml
	kubectl apply -f kubernetes/namespaces/cw-cs-test/cwapi-postgresql.yml
	kubectl apply --namespace=cw-cs-test -f kubernetes/cwai-k8s/cwai-chroma.yml
	kubectl apply --namespace=cw-cs-test -f kubernetes/cwai-k8s/cwai-deployment.yml
	kubectl apply --namespace=cw-cs-test -f kubernetes/cwai-k8s/cwai-service.yml
	

.PHONY:
kube-delete-namespace:
	kubectl delete namespace cw-cs-test

.PHONY:
run:
	poetry run python -m doc2json.main

.PHONY:
run-live:
	poetry run uvicorn doc2json.main:app --host 0.0.0.0 --port 8600 --reload
