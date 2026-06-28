FROM python:3.9-bookworm
ARG DEBIAN_FRONTEND=noninteractive

RUN DEBIAN_FRONTEND=noninteractive \
    && apt-get update \ 
    && apt-get install -y build-essential --no-install-recommends make \
        ca-certificates \
        git \
        libssl-dev \
        zlib1g-dev \
        libbz2-dev \
        libreadline-dev \
        libsqlite3-dev \
        wget \
        curl \
        llvm \
        libncurses5-dev \
        xz-utils \
        tk-dev \
        libxml2-dev \
        libxmlsec1-dev \
        libffi-dev \
        liblzma-dev \
        clang \
        python3-clang

# install unstructured requirements https://docs.unstructured.io/open-source/introduction/quick-start
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends libreoffice libmagic-dev tesseract-ocr poppler-utils pandoc libgl1 tesseract-ocr-* python3-nltk

# Python 3.9 is already provided by the base image (python:3.9-bookworm).
# Install Poetry via pip on that interpreter (the pyenv + curl-installer dance
# was redundant and unreliable).
ENV POETRY_NO_INTERACTION=1
RUN pip install --upgrade pip setuptools wheel \
    && pip install "poetry==1.8.5" \
    && poetry config virtualenvs.in-project true

WORKDIR /app
COPY pyproject.toml poetry.lock ./
RUN touch README.md
COPY doc2json ./doc2json
# The committed lock is out of sync with pyproject.toml; refresh the hash
# without upgrading any pinned versions, then install. The dependency set pulls
# large CUDA wheels from PyPI, so allow long timeouts and retry transient stalls
# (Poetry caches downloaded artifacts, so each retry resumes where it left off).
ENV POETRY_REQUESTS_TIMEOUT=300
RUN poetry lock --no-update \
    && ( poetry install --without dev \
      || poetry install --without dev \
      || poetry install --without dev \
      || poetry install --without dev )

# Pre-download NLTK data. `unstructured` disables nltk.download (CVE-2024-39705)
# and instead fetches a bundle from an S3 URL that now returns 403, which breaks
# docx/text parsing. Seeding the data here makes unstructured find it locally and
# skip that broken download.
RUN /app/.venv/bin/python -m nltk.downloader -d /usr/share/nltk_data \
    punkt punkt_tab averaged_perceptron_tagger averaged_perceptron_tagger_eng

ENTRYPOINT ["poetry", "run", "python", "-m", "doc2json.main"]
# ENTRYPOINT ["bash"]
