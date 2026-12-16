text ="Technology has changed the way people live, work, communicate, and learn. Today, technology plays an important role in education, healthcare, business, and entertainment. People use technology every day to access information, communicate with friends, and complete their work. Learning new technology skills helps people prepare for the future. In the world of technology, artificial intelligence has become one of the most interesting developments. AI helps people analyse data, solve problems, and make better decisions. Many companies use AI to improve their business operations and provide better services. Data is an important part of artificial intelligence because AI systems learn from data and identify patterns. Computer systems process large amounts of data to generate useful information. Learning programming helps people understand how computer systems work. Python is a popular programming language used in AI, data science, automation, and software development. People learning Python can build projects, analyse data, and develop applications. Technology continues to grow, and people must continue learning to keep up with changes. AI and computer technology are creating new opportunities for students and professionals. Learning AI, understanding data, and developing computer skills can help people build successful careers in the technology industry."
l=text.split()
longest=""
longcount=0

for i in l:
    if len(i)>longcount:
        longcount=len(i)
        longest=i

freq={}
for i in l:
    freq[i]=l.count(i)

result = sorted(freq, key=freq.get, reverse=True)
top=result[:10]
print("Total number of words:",len(l))
print("The longest word is:",longest)
print("10 Most common words:")
for i in top:
    print(i,":",freq[i])