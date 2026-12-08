from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

def fixed_size_chunking(text:str,chunk_size:int=500,chunk_overlap:int=50)->list[str]:
    splitter=CharacterTextSplitter(
        separator="",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_text(text)

def recursive_chunking(text:str,chunk_size:int=500,chunk_overlap:int=50)->list[str]:
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n","\n"," ",""]
    )
    return splitter.split_text(text)