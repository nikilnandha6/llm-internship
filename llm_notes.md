# Large Language Models
A LLM is a model that is trained with a vast amount of data to generate content(can be text, images or anything else) like a human for the query given by the user. The query provided by the user is converted into token by the machine itself as it cannot understand the plain simple text we give to it. The tokens are then converted into numbers(vectors) which the machine can understand and this process is called embedding. The vectors are stored in a vector database which helps in predicting the next suitable word for the current one to convey the precise information for the user query.

# Tokens
Tokens are the form of plain text given by the users which the LLM can process. Tokenizer takes care of the the process and the process is called tokenization where the words are split into tokens. The split may not be always just based on words, it can be any part of the text.
example:'He is playing'
it can be split like:['He','is','playing'] or ['He','is','play','ing']
The splitting is based on the trained data

# Prompts
Prompts are the query that are given to the LLMs by the user. How well the prompt is structured and understandable by the LLM decides how much relevant the generated answer is going to be. The process of designing a well structured prompt is called prompt engineering and it contains 5 types:
1. zero shot prompting: the query is directly given without any examples
2. one shot prompting: only one example is given with the query
3. few shot prompting: multiple prompts are given with the query
4. role based prompting: the LLM would act as the role mentioned 
5. chain of thought: to get step by step answers for the query

# Context Window
Context window is how much previous information the LLM can access and answer based on it. The context window's capacity is measured in tokens. Each query and its response uses tokens and when the usage reaches the capacity, the old conversations maybe summarised or removed to make space for the new conversation. So if the capacity of context window is high, then the previous information used to provide results will also be higher.

# Temperature
It is the measure of how random and unperdictable the answer will be. It ranges from 0.0 to 1.0 or 2.0 with 0.0 being the lowest and the results it produce will be very basic and predictable. It is not ideal for creative writing but can be useful in while learning about something while 1.0 or 2.0 is very much useful in creative writing and not ideal for learning purposes.

# Model size
A model basically contains billions of parameters, which are useful for understanding and learning patterns. The higher the parameter count, the more complex patterns the model can understand. If the parameter count is high, then the processing time, memory usage, accuracy and the running cost will also be higher. Higher parameter doesnt automatically ensure that the model is a good one, it also depends on the model's training conditions. If they are not good, then a lower parameters models with good training conditions can also be better

# Open-source vs closed models
Open source models are the models whose trained weights are publicly available and people can download and use it in their own computer or server and fine tune it according to their needs. Whereas the weights of the closed models will not be available for download but they can be used through API keys or applications.


# Ollama model
- Model name : llama3.2
- Model size : 3B
- Reason : Based on comparing multiple popular models between 1b to 4b sizes (llama3.2:1b, gemma3:4b, qwen2.5:3b, phi4-mini(3.8b), deepseek-r1:1.5b) i found the results generated to be more easily understandable like the models above 3b sizes.