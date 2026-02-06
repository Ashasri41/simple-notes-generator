from transformers import pipeline
generator = pipeline(
    "text_generation",
    model = "gpt2-medium"
)
def generate_notes(topic):            
prompt = f"write simple beginner friendly notes in bullet points about{topic}."
result = generator(
prompt,
max_length=150,                  #words in output
temperature=0.7,                #level _medium
repetation_penalty=1.5
do_sample=True                   #every time dfferent answer
num_return_sequences=1           #dont repeat again 150 words or dont give second output
) 
return result[0]
topic=input("enter the topic name")
notes = generate_notes(topic)
print(notes)