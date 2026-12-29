# Mr.Horse

       ..                                    
         .:-...                                 
        .:**+*+-:.                              
      ..=**###**+*:.                            
      -*###==*##*+*#:.       ......             
       .:.. .-***++**+-...:==*###*=-:..         
            ..+*+++**###%###**%%***+**=.        
              :++==++=*###++**#%#*#%+##-.       
              .#****#*###*+***%%#*%%:#%+.       
              .-##%%##%%%##%#:*%%%%-.*%=.       
               .-#%-........  .*%#*..=%=.       
                :%%.....      ..%%%=.-#=.       
                :%#..          .**+%.:+-..      
                .*%...         .*+.*:.....      
                .%*...        .:*:.+*....       
              ..=+=..       ..-+..:+....        

A terminal AI study assistant that runs locally with [Ollama](https://ollama.com). It searches your own text notes and uses the relevant parts to answer your questions (retrieval-augmented generation, or RAG).

## Features

- Chats in the terminal using the `qwen2.5:3b` model
- Searches your `.txt` notes using `nomic-embed-text` embeddings and ChromaDB
- Re-indexes only new or changed files, and removes deleted ones from the index
- Includes the last 3 exchanges with each question, so you can ask follow-ups
- Shows a random startup banner

## Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/download), installed and running

## Installation

1. Install the Python packages:

   ```bash
   pip install ollama chromadb pyfiglet
   ```

2. Download the models:

   ```bash
   ollama pull qwen2.5:3b
   ollama pull nomic-embed-text
   ```

3. Create a `knowledge` folder next to the scripts and put your `.txt` notes in it.

## Project structure

```
.
├── project.py    # Chat loop and startup banner
├── rag.py        # Chunking, embedding and search
├── knowledge/    # Your .txt notes (you create this)
└── chromadb/     # Vector database (created automatically)
```

## Usage

Run from inside the project folder, because the `knowledge` and `chromadb` paths are relative to where you run the command:

```bash
python project.py
```

| Command         | Action             |
|-----------------|--------------------|
| `exit` / `quit` | Close the program  |
| `clear`         | Clear the screen   |

To test the search on its own:

```bash
python rag.py
```

## How it works

1. Each note is split into chunks of up to 500 words, overlapping by 75 words.
2. Each chunk is embedded and stored in ChromaDB with a hash of its source file.
3. Your question is embedded, and the 3 closest chunks are retrieved.
4. The chunks, your question and the recent chat history are sent to the model.

## Configuration

| Setting                     | Location                       | Default            |
|-----------------------------|--------------------------------|--------------------|
| Chat model                  | `MODEL` in `project.py`        | `qwen2.5:3b`       |
| Context size                | `num_ctx` in `project.py`      | 2048               |
| Maximum reply length        | `num_predict` in `project.py`  | 256                |
| Temperature                 | `temperature` in `project.py`  | 0.7                |
| Embedding model             | `get_embedding()` in `rag.py`  | `nomic-embed-text` |
| Chunk size and overlap      | `split_text()` in `rag.py`     | 500 / 75 words     |
| Number of retrieved chunks  | `search_knowledge()` in `rag.py` | 3                |

If you change the embedding model, chunk size or overlap, delete the `chromadb` folder. Unchanged files are not re-indexed otherwise.

## Lessons Learned

- **RAG basics:** A small local model can answer from my own notes if the relevant chunks are retrieved and added to the prompt, with no retraining.
- **Chunking:** Splitting notes into overlapping chunks helps keep ideas from being cut off at chunk boundaries.
- **Avoiding repeat work:** Hashing each file means only new or changed notes are embedded again.
- **Safer updates:** Creating new embeddings before deleting old ones keeps the existing data if embedding fails.
- **Managing context:** Saving only the plain question in history, and sending only recent exchanges, keeps the prompt from growing endlessly.
- **Running models locally:** Context size and reply length have to be balanced against hardware limits and response quality.
