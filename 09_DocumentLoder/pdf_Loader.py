from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader('pdffile.pdf')

docs=loader.load()

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)


# <----------------------------What the code does---------------------------->
# 1. Creates a PyPDFLoader object.
# 2. Loads the PDF file.
# 3. Stores the loaded documents in docs.
# 4. Prints the type of docs (list).
# 5. Prints the number of documents loaded.
# 6. Prints the actual text content.
# 7. Prints metadata (source file path).