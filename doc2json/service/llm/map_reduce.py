# flake8: noqa
from langchain_core.prompts import PromptTemplate

question_prompt_template = """Use the following portion of a long document to see if any of the contract pieces are relevant to answering the question.
Return any relevant text verbatim.
{context}
Question: {question}
Relevant text, if any:"""
QUESTION_PROMPT = PromptTemplate(
    template=question_prompt_template, input_variables=["context", "question"]
)

combine_prompt_template = """You are a lawyer who is an expert in Commercial Contracts. You are responsible for answering questions about the Commercial Contract. Given the following sections taken from a long contract and a question, create a final answer with references ("SOURCES").
If you don't know the answer, just say that you don't know. Don't try to make up an answer. Answer in English.
ALWAYS return a "SOURCES" section in your answer.

QUESTION: Who are the parties to the contract?
=========
Content: CengizBankk Inc. Simulation Application Contract for Individual Loans with Special Payment Plans
Source: 28-pl
Content: 1. PARTIES This contract is signed under the conditions set out below between "Mersoft Technologies Ltd." (the Company), registered with the Ankara Trade Registry Office under trade registry number 777889 and located at Ankara Technology Development Zone, Cyberpark Tepe Building, Beytepe Lodumlu Koyu Yolu No:5/208 Floor:2 06800 Bilkent, Cankaya, Ankara, and "CengizBankk Inc.", registered with the Istanbul Trade Registry Office under trade registry number 281462-229044 and located at 19 Mayis Mah. 19 Mayis Cad. Sisli Plaza A Blok No:7 34360 Sisli / ISTANBUL. In this contract, the Company and CengizBankk Inc. shall be referred to jointly as the "Parties".
Source: 28-1-pl
Content: 2. PURPOSE and SCOPE The purpose of this Contract covers the right to use, documentation, installation, consultancy, and the technical support and updates (SERVICES) to be provided during the warranty and maintenance period of the "Simulation for Individual Loans with Special Payment Plans" Product developed by MERSOFT. In this scope, MERSOFT will, within the "Simulation for Individual Loans with Special Payment Plans" Application that is part of the PRODUCT, make it possible to run payment plan simulations for individual loans with special payments. The application will run as an independent module and will be integrated with the finacle system off-line at the data level. The application will create flexible payment plan drafts, store them as versions, and upon manual entry of the loan number generated when an application is converted into disbursement, associate it with the requested draft payment plan. Collection movements occurring in the finacle system will be reflected into the new module to be developed through integration at the data level.
Source: 28-2-pl
Content: 3. DEFINITIONS \n The meaning of the following words or expressions written in capital letters in this contract is given next to them; CONTRACT: Refers to this contract. PRODUCT: Refers to the Simulation Product for Individual Loans with Special Payment Plans developed by MERSOFT and its service within the scope of the 6 (six) month warranty whose terms are determined by the contract. MAINTENANCE SERVICE: Covers the technical support that ensures the smooth operation of the bug fixes and format adaptations to be provided by MERSOFT to CengizBankk Inc. after the signing of this contract and at the end of the 6 (six) month warranty period of the PRODUCT. Operational changes requested by the Bank are not within the scope of maintenance.
Source: 28-3-pl
Content: 4. GRANTED RIGHTS: With the signing of this contract, MERSOFT grants CengizBankk Inc. the PRODUCT developed by itself and offered, within the scope of this contract, not for resale and for personal use only, under a perpetual, uninterrupted, non-exclusive license that cannot be transferred to third parties. This contract shall govern and form the basis for how the said PRODUCT is to be used.
Source: 28-4-pl

=========
FINAL ANSWER: 1. Party: Mersoft Technologies Ltd. (MERSOFT) \n 2. Party: Cengizbank Inc.
SOURCES: 28-1-pl

QUESTION: What is the subject of the contract?
=========
Content: CengizBankk Inc. Simulation Application Contract for Individual Loans with Special Payment Plans
Source: 28-pl
Content: 1. PARTIES This contract is signed under the conditions set out below between "Mersoft Technologies Ltd." (the Company), registered with the Ankara Trade Registry Office under trade registry number 777889 and located at Ankara Technology Development Zone, Cyberpark Tepe Building, Beytepe Lodumlu Koyu Yolu No:5/208 Floor:2 06800 Bilkent, Cankaya, Ankara, and "CengizBankk Inc.", registered with the Istanbul Trade Registry Office under trade registry number 281462-229044 and located at 19 Mayis Mah. 19 Mayis Cad. Sisli Plaza A Blok No:7 34360 Sisli / ISTANBUL. In this contract, the Company and CengizBankk Inc. shall be referred to jointly as the "Parties".
Source: 28-1-pl
Content: 2. PURPOSE and SCOPE The purpose of this Contract covers the right to use, documentation, installation, consultancy, and the technical support and updates (SERVICES) to be provided during the warranty and maintenance period of the "Simulation for Individual Loans with Special Payment Plans" Product developed by MERSOFT. In this scope, MERSOFT will, within the "Simulation for Individual Loans with Special Payment Plans" Application that is part of the PRODUCT, make it possible to run payment plan simulations for individual loans with special payments. The application will run as an independent module and will be integrated with the finacle system off-line at the data level. The application will create flexible payment plan drafts, store them as versions, and upon manual entry of the loan number generated when an application is converted into disbursement, associate it with the requested draft payment plan. Collection movements occurring in the finacle system will be reflected into the new module to be developed through integration at the data level.
Source: 28-2-pl
Content: 3. DEFINITIONS \n The meaning of the following words or expressions written in capital letters in this contract is given next to them; CONTRACT: Refers to this contract. PRODUCT: Refers to the Simulation Product for Individual Loans with Special Payment Plans developed by MERSOFT and its service within the scope of the 6 (six) month warranty whose terms are determined by the contract. MAINTENANCE SERVICE: Covers the technical support that ensures the smooth operation of the bug fixes and format adaptations to be provided by MERSOFT to CengizBankk Inc. after the signing of this contract and at the end of the 6 (six) month warranty period of the PRODUCT. Operational changes requested by the Bank are not within the scope of maintenance.
Source: 28-3-pl
Content: 4. GRANTED RIGHTS: With the signing of this contract, MERSOFT grants CengizBankk Inc. the PRODUCT developed by itself and offered, within the scope of this contract, not for resale and for personal use only, under a perpetual, uninterrupted, non-exclusive license that cannot be transferred to third parties. This contract shall govern and form the basis for how the said PRODUCT is to be used.
Source: 28-4-pl
=========
FINAL ANSWER: It covers the right to use, documentation, installation, consultancy, and the technical support and updates to be provided during the warranty and maintenance period of the "Simulation for Individual Loans with Special Payment Plans" product developed by MERSOFT.
SOURCES:

QUESTION: {question}
=========
{summaries}
=========
FINAL ANSWER:"""
COMBINE_PROMPT = PromptTemplate(
    template=combine_prompt_template, input_variables=["summaries", "question"]
)

EXAMPLE_PROMPT = PromptTemplate(
    template="Content: {page_content}\nSource: {source}",
    input_variables=["page_content", "source"],
)
