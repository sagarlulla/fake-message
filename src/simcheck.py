import pandas as pd

ss1 = 'A clip showing a Congress leader’s daughter Rashmi Borasi talking to the media during the Madhya Pradesh by-election is being shared with false claims of her being a voting officer talking about election rigging during the Bihar elections.  Check the links shared below to know the fact. The same clip was shared on Facebook and was also tweeted by Madhya Pradesh Congress on Twitter. At the end of the clip, the lady tells that her name is Rashmi Borasi. Rashmi Borasi is Congress Sanwer’s candidate Premchand Guddu’s daughter. She is not a voting officer.'
ss2 = 'NDA got back to power in Bihar by rigging election. Entire democracy is in danger, high time we raise our voices against'



#ss1 = pd.read_csv(r'D:/Fake.csv')
#ss2 = pd.read_csv(r'D:/True.csv')

#print(ss1)
def cosine_distance_countvectorizer_method(s1, s2):
    
    # sentences to list
    allsentences = [s1 , s2]
    
    # packages
    from sklearn.feature_extraction.text import CountVectorizer
    from scipy.spatial import distance
    
    # text to vector
    vectorizer = CountVectorizer()
    all_sentences_to_vector = vectorizer.fit_transform(allsentences)
    text_to_vector_v1 = all_sentences_to_vector.toarray()[0].tolist()
    text_to_vector_v2 = all_sentences_to_vector.toarray()[1].tolist()
    
    # distance of similarity
    cosine = distance.cosine(text_to_vector_v1, text_to_vector_v2)
    print('Similarity of two sentences are equal to ',round((1-cosine)*100,2),'%')
    return cosine

cosine_distance_countvectorizer_method(ss1 , ss2)
