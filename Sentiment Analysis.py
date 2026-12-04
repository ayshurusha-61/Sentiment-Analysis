import pandas as pd
import matplotlib.pyplot as plt

# 1. Amazon Reviews Data
reviews = [
 "I love this phone, amazing quality and battery",
 "Excellent product, highly recommended",
 "Very good value for money, happy with purchase",
 "Best product I have ever bought",
 "Superb camera and fast delivery",
 "Worst product, waste of money",
 "Very bad quality, broke in 2 days",
 "Terrible experience, never buy again",
 "Poor packaging and late delivery",
 "Not good, disappointed",
 "It is okay, average product",
 "Delivery was fine, product is average",
 "Nothing special, just okay",
 "Works as expected, neither good nor bad",
 "Average quality for the price",
]

# 2. Lexicon Based Sentiment
positive_words = ['love','amazing','excellent','good','best','superb','happy','recommended','fast','great']
negative_words = ['worst','waste','bad','terrible','poor','disappointed','broke','never','late','not']

def get_sentiment(text):
    t = text.lower()
    pos = sum(1 for w in positive_words if w in t)
    neg = sum(1 for w in negative_words if w in t)
    score = pos - neg
    if score > 0: return 'Positive', score
    elif score < 0: return 'Negative', score
    else: return 'Neutral', score

# 3. Make Table
results = []
for r in reviews:
    s, sc = get_sentiment(r)
    results.append([r, s, sc])
df = pd.DataFrame(results, columns=['Review','Sentiment','Score'])
print(df)
print(df['Sentiment'].value_counts())

# 4. Charts
summary = df['Sentiment'].value_counts()
fig, axes = plt.subplots(1,2, figsize=(11,4.5))
axes[0].bar(summary.index, summary.values, color=['#C44E52','#55A868','#4C72B0'])
axes[0].set_title('Sentiment Count')
axes[1].pie(summary.values, labels=summary.index, autopct='%1.1f%%')
axes[1].set_title('Sentiment Share')
plt.show()