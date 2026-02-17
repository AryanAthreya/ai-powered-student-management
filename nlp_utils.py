from textblob import TextBlob

def analyze_sentiment(text:str):
    blob=TextBlob(text)
    polarity = blob.sentence.polarity

    if polarity > 0:
        sentiment = "positive"
    elif polarity < 0:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    return {
        "polarity":polarity,
        "subjectivity":subjectivity,
        "sentiment":sentiment
    }

def smart_search(students:list,query:str):
    query=query.lower()
    result=[]
    for student in students:
        if(query in student.name.lower() or query in student.course.lower()):
            result.append(student)
    return result

