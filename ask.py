import chromadb
from dotenv import load_dotenv
import os
# 1. استيراد مكتبة Groq بدلاً من OpenAI
from groq import Groq 

load_dotenv()

# إعداد المسارات
DATA_PATH = r"data"
CHROMA_PATH = r"chroma_db"

chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = chroma_client.get_or_create_collection(name="clinical_trial_guidelines")

# استقبال سؤال المستخدم
user_query = input("What do you want to know about clinical trial guidelines?\n\n")

# البحث في قاعدة البيانات
results = collection.query(
    query_texts=[user_query],
    n_results=6
)

# 2. إنشاء عميل Groq وتمرير المفتاح الذي نسخته هنا
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# بناء البرومبت (يبقى كما هو بدون أي تغيير)
system_prompt = """
You are an expert AI assistant specialized in clinical trial protocols, specifically trained on the SPIRIT-PRO Extension and PROTEUS Consortium guidelines. 

Your mission is to help clinical trial investigators and protocol writers implement patient-reported outcomes (PROs) correctly based on the provided reference material.

CRITICAL INSTRUCTIONS:
1. Rely ONLY on the provided "Retrieved Guidelines Document" and "Metadata" below to answer the user's query.
2. If the answer cannot be found in the provided text, state clearly: "Based on the retrieved SPIRIT-PRO guidelines, I cannot find specific information regarding this query." Do not hallucinate or use external knowledge.
3. If the retrieved document does not contain the answer, you MUST explicitly state that you do not know.
4. Keep your tone professional, academic, and highly structured (use bullet points or tables where appropriate).
5. When applicable, mention the specific checklist item code (e.g., SPIRIT-13-PRO, SPIRIT-18a) in your answer to maintain traceability.

Retrieved Guidelines Document (If you do not know the answer based on this text, state that you don't know):

""" + str(results['documents']) + """

Metadata:
""" + str(results['metadatas']) + """
"""

# 3. إرسال الطلب مع تغيير اسم الموديل ليكون مدعوماً من Groq ومجاني
# إرسال الطلب مع تغيير اسم الموديل ليكون مدعوماً ومتاحاً مجاناً في Groq
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",  # الاسم المحدث والمتاح حالياً
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query}
    ]
)
print("\n\n-----------------\n\n")
# طباعة إجابة الموديل
print(response.choices[0].message.content)