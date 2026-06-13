# Campus Help Assistant

## Project Overview

Campus Help Assistant is a LangGraph-based intelligent student support system designed to answer student queries using official university documents.

The system provides information related to attendance policies, hostel regulations, library services, examination guidelines, and other campus-related topics.

The application combines LangGraph, LangChain, ChromaDB, Gemini AI, Conversational Memory, and RAG Architecture to deliver accurate and context-aware responses.

---

# Problem Statement

Students often struggle to find information from multiple university documents.

Important information is distributed across:

* Attendance Policies
* Hostel Regulations
* Library Guidelines
* Examination Rules

This project centralizes information access through a conversational AI assistant.

---

# Objectives

* Provide instant access to university information
* Answer student queries accurately
* Reduce administrative workload
* Improve information accessibility
* Support contextual conversations

---

# Technologies Used

## Frontend

* Streamlit

## Backend

* Python

## AI & LLM

* Gemini AI

## Frameworks

* LangGraph
* LangChain

## Database

* ChromaDB

## Embedding Model

* HuggingFace Embeddings

## Architecture

* Retrieval Augmented Generation (RAG)

---

# Project Structure

AI_WORKSHOP_CAMPUS_HELP_AGENT

├── app.py

├── agent.py

├── rag.py

├── memory.py

├── approval.py

├── .env

├── documents/

├── chroma_db/

└── README.md

---

# File Description

## app.py

Main Streamlit User Interface.

Responsibilities:

* Accept student queries
* Display responses
* Display conversation history

---

## agent.py

Main LangGraph Agent.

Responsibilities:

* Query Processing
* Tool Execution
* Response Generation

---

## rag.py

Responsible for:

* Embeddings Generation
* ChromaDB Storage
* Document Retrieval

---

## memory.py

Responsible for:

* Conversation History
* Context Management

---

## approval.py

Responsible for:

* Sensitive Query Detection
* Human Approval Handling

---

## documents/

Stores university documents.

Examples:

* attendance.txt
* hostel.txt
* library.txt
* exam.txt

---

## chroma_db/

Stores vector embeddings.

---

## .env

Stores Gemini API Key.

Example:

GOOGLE_API_KEY=YOUR_API_KEY

---

# System Architecture

Student Query
↓
LangGraph Agent
↓
Approval Check
↓
Retriever Tool
↓
ChromaDB
↓
University Documents
↓
Gemini AI
↓
Response

---

# RAG Workflow

University Documents
↓
Text Chunking
↓
Embeddings
↓
ChromaDB
↓
Semantic Search
↓
Relevant Context
↓
Gemini AI
↓
Final Answer

---

# LangGraph Workflow

Student Query
↓
Agent
↓
Approval Node
↓
Retriever Node
↓
Response Node
↓
Final Output

---

# Features

## Attendance Information

Provides attendance-related information.

## Hostel Information

Provides hostel rules and regulations.

## Library Information

Provides library policies and timings.

## Examination Information

Provides exam-related guidelines.

## Conversational Memory

Maintains previous conversation context.

## Human Approval Node

Handles sensitive requests.

---

# Sample Questions

* What is minimum attendance?
* What is hostel entry time?
* What are library timings?
* What is the examination fee?
* Can I get a fee refund?

---

# How to Run

## Create Virtual Environment

python -m venv venv

## Activate Environment

.\venv\Scripts\Activate.ps1

## Install Dependencies

pip install -r requirements.txt

## Add API Key

Create .env file

GOOGLE_API_KEY=YOUR_API_KEY

## Create Vector Database

python test_rag.py

## Run Application

python -m streamlit run app.py

---

# Expected Output

* Student Query Answering
* Context-Aware Responses
* Memory-Based Conversations
* Approval Handling
* Document-Based Information Retrieval

---

# Future Enhancements

* PDF Document Support
* Student Portal Integration
* Voice Assistant Support
* Multi-Language Support
* Real-Time University Notifications

---

# Conclusion

Campus Help Assistant is a LangGraph-powered AI agent that combines RAG, ChromaDB, Gemini AI, and conversational memory to provide accurate, context-aware access to university information.
