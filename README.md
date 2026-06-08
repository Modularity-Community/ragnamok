# Local RAG Modularity Project

Local RAG Modularity Project adalah project pembelajaran untuk membangun sistem **Retrieval-Augmented Generation (RAG)** dari awal secara modular dan berjalan secara lokal.

Project ini bertujuan untuk memahami arsitektur RAG secara end-to-end, mulai dari document ingestion, vector database, retrieval, prompt engineering, local LLM, hingga integrasi dengan Telegram Bot.

## Project Goals

Tujuan utama project ini adalah membuat chatbot lokal yang dapat menjawab pertanyaan berdasarkan dokumen yang sudah di-ingest ke dalam vector database.

Flow utama sistem:

```text
User bertanya via Telegram
        ↓
FastAPI Backend menerima request
        ↓
Retriever mencari context relevan dari Qdrant
        ↓
Prompt dibangun berdasarkan context
        ↓
Local LLM menghasilkan jawaban
        ↓
Jawaban dikirim kembali ke Telegram
```

## Tech Stack

Project ini menggunakan beberapa komponen utama:

```text
Backend API        : FastAPI
Bot Interface      : Telegram Bot
Vector Database    : Qdrant
Embedding Model    : Sentence Transformers / Local Embedding Model
LLM Runtime        : Ollama / llama.cpp
LLM Model          : Local LLM, contoh llama3.2:3b
Language           : Python
Container          : Docker / Docker Compose
```

## Architecture Overview

Arsitektur awal project menggunakan pendekatan **Modular Monolith**.

Artinya, aplikasi utama tetap berada dalam satu codebase, namun setiap bagian dipisahkan berdasarkan module agar mudah dikembangkan oleh beberapa orang.

```text
rag-local-project/
│
├── app/
│   ├── api/
│   │   ├── ask.py
│   │   ├── upload.py
│   │   └── health.py
│   │
│   ├── bot/
│   │   └── telegram_bot.py
│   │
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── cleaner.py
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   ├── vector_store.py
│   │   └── ingest.py
│   │
│   ├── rag/
│   │   ├── retriever.py
│   │   ├── prompt.py
│   │   └── rag_chain.py
│   │
│   ├── llm/
│   │   ├── ollama_client.py
│   │   └── benchmark.py
│   │
│   ├── config.py
│   └── main.py
│
├── data/
│   └── raw/
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

## Module Responsibilities

### 1. Backend & Telegram Bot

Module ini bertanggung jawab untuk menyediakan API backend dan integrasi Telegram Bot.

Tanggung jawab:

```text
- Setup FastAPI
- Integrasi Telegram Bot
- Endpoint /ask
- Endpoint /health
- Endpoint /upload
- Session handling user Telegram
- Format jawaban ke Telegram
- Logging request/response
```

Deliverable:

```text
- Bot bisa menerima pertanyaan
- Bot bisa memanggil backend
- Bot bisa menampilkan jawaban
- Logging request/response
```

### 2. RAG Pipeline & Prompt Engineering

Module ini bertanggung jawab untuk mengatur alur utama RAG, mulai dari mengambil context dari vector database sampai membangun prompt untuk LLM.

Tanggung jawab:

```text
- Membuat flow query RAG
- Membuat retriever
- Membuat prompt template
- Mengatur top_k
- Mengatur fallback jika context tidak ditemukan
- Membuat format jawaban dengan sumber
```

Deliverable:

```text
- User bertanya
- Sistem mengambil context relevan
- LLM menjawab berdasarkan context
- Jawaban mencantumkan sumber dokumen
```

### 3. Document Processing & Vector Database

Module ini bertanggung jawab untuk memproses dokumen mentah menjadi data yang siap digunakan oleh RAG.

Tanggung jawab:

```text
- Parser dokumen PDF/TXT/MD/DOCX
- Text cleaning
- Chunking
- Embedding
- Insert ke Qdrant vector database
- Metadata dokumen
```

Deliverable:

```text
- Script ingest dokumen
- Data chunk tersimpan di Qdrant
- Metadata file/page/section tersimpan
- Command reindex dokumen
```

### 4. Local LLM, Optimization & TurboQuant Research

Module ini bertanggung jawab untuk menjalankan model bahasa lokal dan melakukan evaluasi performa.

Tanggung jawab:

```text
- Setup Ollama / llama.cpp
- Test beberapa model lokal
- Benchmark latency dan memory
- Test quantized model
- Research TurboQuant
- Dokumentasi hasil eksperimen
```

Deliverable:

```text
- Model lokal berjalan
- Rekomendasi model terbaik untuk PC lokal
- Benchmark response time
- Catatan penggunaan RAM/VRAM
- Report apakah TurboQuant feasible untuk project
```

## RAG Flow

Flow lengkap sistem RAG:

```text
1. Dokumen dimasukkan ke folder data/raw
2. Script ingestion dijalankan
3. Dokumen dibaca oleh parser
4. Text dibersihkan
5. Text dipotong menjadi chunk
6. Setiap chunk diubah menjadi embedding
7. Chunk, embedding, dan metadata disimpan ke Qdrant
8. User mengirim pertanyaan
9. Pertanyaan diubah menjadi embedding
10. Retriever mencari chunk paling relevan di Qdrant
11. Context dimasukkan ke prompt
12. Local LLM membuat jawaban
13. Jawaban dikembalikan dengan sumber dokumen
```

## MVP Scope

Untuk versi awal, project tidak langsung dibuat terlalu kompleks.

MVP scope:

```text
Input:
- Dokumen lokal dalam folder /data/raw

Process:
- python ingest.py
- Generate chunk
- Generate embedding
- Simpan ke Qdrant vector database

Chat:
- User bertanya via Telegram
- Backend mencari context
- LLM menjawab berdasarkan context
- Bot mengirim jawaban + sumber
```

Fitur yang tidak dikerjakan di awal:

```text
- Multi-user permission kompleks
- Dashboard admin
- Fine-tuning model
- TurboQuant production
- Agent tools kompleks
- Web crawling otomatis
```

## Roadmap

### Week 1 - Basic RAG

Target:

```text
- Telegram bot aktif
- FastAPI aktif
- Ollama aktif
- Qdrant aktif
- Bisa ingest dokumen .txt/.md
- Bisa tanya jawab dari Telegram
```

Output:

```text
MVP chatbot lokal.
```

### Week 2 - Better Document Processing & Retrieval

Target:

```text
- Support PDF
- Support DOCX
- Chunking lebih bagus
- Metadata sumber
- Jawaban menggunakan citation
- Tambah threshold retrieval
```

Output:

```text
Chatbot bisa menjawab berdasarkan dokumen dengan sumber.
```

### Week 3 - Evaluation & Optimization

Target:

```text
- Buat dataset pertanyaan uji
- Ukur retrieval accuracy
- Bandingkan model 3B, 4B, 7B/8B
- Ukur response time
- Optimasi prompt
```

Output:

```text
RAG lebih stabil dan bisa dievaluasi.
```

### Week 4 - TurboQuant Research Branch

Target:

```text
- Pelajari paper TurboQuant
- Cek implementasi yang tersedia
- Bandingkan dengan quantization biasa
- Buat laporan feasibility untuk hardware RTX 3050
```

Output:

```text
Keputusan teknis: TurboQuant dipakai, ditunda, atau hanya menjadi research note.
```

## Getting Started

### 1. Clone Repository

```bash
git clone <repository-url>
cd rag-local-project
```

### 2. Create Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Copy file `.env.example` menjadi `.env`.

```bash
cp .env.example .env
```

Contoh isi `.env`:

```env
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=rag_documents

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

### 5. Run Qdrant

Jalankan Qdrant menggunakan Docker Compose.

```bash
docker compose up -d
```

Qdrant dashboard dapat diakses melalui:

```text
http://localhost:6333/dashboard
```

### 6. Prepare Documents

Masukkan dokumen ke folder:

```text
data/raw/
```

Contoh:

```text
data/raw/sample.md
data/raw/manual.txt
```

Untuk MVP awal, format yang diprioritaskan:

```text
.txt
.md
```

Format berikut akan ditambahkan pada tahap selanjutnya:

```text
.pdf
.docx
```

### 7. Ingest Documents

Jalankan script ingestion:

```bash
python -m app.ingestion.ingest --path data/raw
```

Untuk melakukan reindex dokumen:

```bash
python -m app.ingestion.ingest --path data/raw --reindex
```

Reindex digunakan ketika:

```text
- Dokumen berubah
- Chunking strategy berubah
- Embedding model diganti
- Data lama di Qdrant perlu diganti
- Metadata perlu diperbaiki
```

### 8. Run Ollama

Pastikan Ollama sudah terinstall dan berjalan.

Pull model lokal:

```bash
ollama pull llama3.2:3b
```

Cek model yang tersedia:

```bash
ollama list
```

### 9. Test RAG via Terminal

Jalankan:

```bash
python -m app.main
```

Contoh pertanyaan:

```text
Apa isi dokumen ini?
```

```text
Flowmeter digunakan untuk apa?
```

### 10. Run FastAPI

Jalankan backend:

```bash
uvicorn app.main:app --reload
```

API berjalan di:

```text
http://localhost:8000
```

Health check:

```text
GET /health
```

Ask endpoint:

```text
POST /ask
```

Contoh request:

```json
{
  "question": "Apa itu Fuel Management System?"
}
```

Contoh response:

```json
{
  "answer": "Fuel Management System adalah sistem untuk memantau konsumsi bahan bakar secara real-time.",
  "sources": [
    {
      "source_file": "sample.md",
      "chunk_index": 0,
      "score": 0.82
    }
  ]
}
```

## Qdrant Data Format

Setiap chunk dokumen disimpan ke Qdrant dengan format payload seperti berikut:

```json
{
  "document_id": "document_hash_id",
  "source_file": "sample.md",
  "file_path": "data/raw/sample.md",
  "file_type": "md",
  "chunk_index": 0,
  "text": "Isi chunk dokumen..."
}
```

Vector embedding disimpan bersama payload tersebut.

Data ini digunakan oleh retriever untuk mencari context paling relevan berdasarkan pertanyaan user.

## Retrieval Configuration

Konfigurasi retrieval awal:

```text
top_k = 5
score_threshold = 0.3
distance = COSINE
```

Penjelasan:

```text
top_k:
Jumlah maksimal chunk yang diambil dari Qdrant.

score_threshold:
Batas minimal relevansi context.

distance:
Metode perhitungan similarity antar vector.
```

## Prompt Strategy

Prompt RAG harus memastikan LLM hanya menjawab berdasarkan context yang ditemukan.

Prinsip prompt:

```text
- Jawab hanya berdasarkan context
- Jika context tidak cukup, jawab tidak menemukan informasi
- Gunakan bahasa Indonesia yang jelas
- Sertakan sumber dokumen
```

Fallback response:

```text
Maaf, saya tidak menemukan informasi tersebut di dokumen.
```

## Example Prompt Format

```text
Kamu adalah assistant RAG lokal.

Jawab pertanyaan user hanya berdasarkan CONTEXT yang diberikan.
Jika jawaban tidak tersedia di CONTEXT, jawab:
"Maaf, saya tidak menemukan informasi tersebut di dokumen."

CONTEXT:
[Source 1]
File: sample.md
Chunk: 0
Content:
...

PERTANYAAN USER:
...

FORMAT JAWABAN:
- Jawaban:
- Sumber:
```

## Development Notes

### Recommended Development Order

```text
1. Setup Qdrant
2. Buat ingestion pipeline untuk .txt dan .md
3. Simpan chunk dan metadata ke Qdrant
4. Buat retriever
5. Buat prompt template
6. Integrasikan ke Ollama
7. Buat endpoint /ask
8. Integrasikan Telegram Bot
9. Tambahkan support PDF dan DOCX
10. Tambahkan evaluasi retrieval
```

### Important Notes

```text
- Jangan langsung membuat fitur terlalu kompleks.
- Fokus pertama adalah membuat basic RAG berjalan.
- Pastikan setiap jawaban memiliki sumber.
- Pastikan fallback berjalan ketika context tidak ditemukan.
- Pastikan ingestion dapat dijalankan ulang dengan command reindex.
```

## Team Task Summary

```text
Orang 1:
Backend API dan Telegram Bot

Orang 2:
RAG Pipeline, Retriever, Prompt Engineering

Orang 3:
Document Processing, Embedding, Qdrant Vector Database

Orang 4:
Local LLM, Optimization, TurboQuant Research
```

## Future Improvements

Beberapa improvement yang bisa ditambahkan setelah MVP berjalan:

```text
- PDF parser dengan page-level metadata
- DOCX parser
- Token-based chunking
- Hybrid search
- Reranker
- Better citation format
- Evaluation dataset
- Retrieval accuracy measurement
- Model benchmark dashboard
- Multi-document filtering
- File upload endpoint
- Background ingestion job
- Dockerized full stack
```

## License

This project is intended for learning and research purposes.
