from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

class Youtube_Video:
    def __init__(self, video_id):
        self.video_id = video_id
        self.transcript = self.fetch_youtube_transcript()
        self.vector_store = None

    def fetch_youtube_transcript(self) -> str:
        """
        Fetches the transcript for a given YouTube video ID.
        """
        loader = YoutubeLoader.from_youtube_url(
            f"https://www.youtube.com/watch?v={self.video_id}", add_video_info=False
        )
        documents = loader.load()
        return documents[0].page_content if documents else "No transcript available."

    def split_transcript(self, chunk_size=500, overlap=50) -> list:
        """
        Splits the transcript into chunks for processing.

        Args:
            transcript (str): The full transcript text.
            chunk_size (int): The size of each chunk.
            overlap (int): The number of overlapping characters between chunks.
        Returns:
            list: A list of transcript chunks.
        """
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.create_documents([self.transcript])
        return chunks

    def create_vector_store(self, chunks):
        """
        Creates a vector store from the transcript chunks.
        """
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        embeddings = HuggingFaceEmbeddings(model_name=model_name)
        vector_store = FAISS.from_documents(chunks, embeddings)
        return vector_store

    def fetch_relevant_info_from_vector_store(self, vector_store, query):
        """
        Uses the vector store to retrieve relevant information based on the query.
        """
        retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})
        results = retriever.invoke(query)
        text = "\n".join([doc.page_content for doc in results])
        return text

    def answer_from_gemini(self, context, question, api_key):

        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=api_key)

        prompt = PromptTemplate(
            template="Based on the following context: {context}, answer the question: {question} if context is relevant. If not, respond with 'The provided context does not contain the answer.'",
            input_variables=["context", "question"]
        )

        parser = StrOutputParser()

        chain = prompt | llm | parser

        ans = chain.invoke({
            "context": context,
            "question": question
        })

        return ans

    def get_answer(self, video_id, question, api_key):
        """
        Main method to get answer for a question about the video.
        """
        try:
            # Create vector store if not already created
            if self.vector_store is None:
                chunks = self.split_transcript()
                self.vector_store = self.create_vector_store(chunks)
            
            # Get relevant context from vector store
            context = self.fetch_relevant_info_from_vector_store(self.vector_store, question)
            
            # Get answer from Gemini
            answer = self.answer_from_gemini(context, question, api_key)
            
            return answer
        except Exception as e:
            return f"Error processing question: {str(e)}"



