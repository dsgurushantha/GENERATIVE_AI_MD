# Data:
# Welcome to NextGen Tech Solutions Pvt Ltd. This Human Resources Policy document defines
# the principles, rules, and structured processes that govern employment within the organization.
# Vision: To become a globally respected technology company known for ethical innovation, operational
# excellence, and employee empowerment.
# -----------------------------------------------------------------------------------------------------------------
# chunks:
# chunk1: Welcome to NextGen Tech Solutions Pvt Ltd. This Human Resources Policy document defines the principles
# chunk2: Policy document defines the principles, rules, and structured processes that govern employment within 
#         the organization. Vision: To become a globally respected technology
# chunk3: To become a globally respected technology company known for ethical innovation, operational excellence,
#         and employee empowerment.

from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text):
    # Here for chunking the data randomly so we are following the process
    # called RecursiveCharacterTextSplitter with 2 parameters
    # chunk_size and chunk_overlap
    # after 500 character data is break and create the chunks using chunk_size parameter and so on...
    # to get meaning in between the chunks we need to overlap: to bring corelation between
    # chunks we need to overlap using chunk_overlap parameter
    # Overlapping will provide the relation ship between the chunks and get the proper meaning
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )
    
    return splitter.split_text(text)