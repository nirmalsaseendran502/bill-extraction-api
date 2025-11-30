import google.generativeai as genai

genai.configure(api_key="AIzaSyAvGOq_cpBQJU94GrKiQWkmqGvO7K17nQY")

print("Listing available models:\n")

for m in genai.list_models():
    print(m.name, " | supports:", m.supported_generation_methods)
