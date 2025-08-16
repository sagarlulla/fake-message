import pandas as pd
ss2 = 'NDA got back to power in Bihar by rigging election. Entire democracy is in danger, high time we raise our voices against'

ss1=[
    'An old image of Burj Khalifa is edited and is shared on social media with the false caption “Burj Khalifa Lights Up For Rohit Sharma And Mumbai Indians ” after Mumbai Indians lifted the IPL trophy for the record fifth time. The image on search in Google can be seen in the article published by EMIRATES 24|7 on Monday, April 04, 2016. In fact, no such post was found on Rohit Sharma’s social account. If it were true, the cricketer would have shared it with all. Unfortunately, it is a piece of fake information.',
    'A clip showing a Congress leader’s daughter Rashmi Borasi talking to the media during the Madhya Pradesh by-election is being shared with false claims of her being a voting officer talking about election rigging during the Bihar elections.  Check the links shared below to know the fact. The same clip was shared on Facebook and was also tweeted by Madhya Pradesh Congress on Twitter. At the end of the clip, the lady tells that her name is Rashmi Borasi. Rashmi Borasi is Congress Sanwer’s candidate Premchand Guddu’s daughter. She is not a voting officer.'
]

#ss1 = pd.read_csv(r'D:/Fake.csv')
#ss2 = pd.read_csv(r'D:/True.csv')

#print(ss1)

# packages
from sklearn.feature_extraction.text import CountVectorizer
from scipy.spatial import distance
    
def cosine_distance_countvectorizer_method(s2=''):
    
    # sentences to list
    cosines=[]
    
    for sent in ss1:
        allsentences = [s2]
        allsentences.append(sent)
        # text to vector
        vectorizer = CountVectorizer()
        all_sentences_to_vector = vectorizer.fit_transform(allsentences)
        text_to_vector_v1 = all_sentences_to_vector.toarray()[0].tolist()
        text_to_vector_v2 = all_sentences_to_vector.toarray()[1].tolist()
    
        # distance of similarity
        cosine = distance.cosine(text_to_vector_v1, text_to_vector_v2)
        cosines.append(cosine)
    
    return round((1-max(cosines))*100,2)

# cosine_distance_countvectorizer_method(ss1 , ss2)
