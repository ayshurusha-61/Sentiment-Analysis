# Amazon Reviews Sentiment Analysis

## About the Project

This project performs sentiment analysis on Amazon product reviews using Python. It analyzes customer feedback and classifies each review into three categories: Positive, Negative, and Neutral.

The project uses a lexicon-based approach, where predefined positive and negative words are used to identify the sentiment of each review.

## Why This Project?

Customer reviews help businesses understand customer satisfaction and product performance.

Manually reading and analyzing every review can be time-consuming. This project simplifies the process by automatically identifying the sentiment of reviews and presenting the results through tables and charts.

## Technologies Used

- Python
- Pandas
- Matplotlib

## How It Works

1. **Review Collection:** A list of 15 sample Amazon product reviews is provided.
2. **Sentiment Analysis:** Predefined positive and negative word lists are used to analyze each review.
3. **Score Calculation:** The number of positive words is subtracted from the number of negative words to calculate the sentiment score.
4. **Sentiment Classification:** Based on the score:
   - Positive: Score greater than 0
   - Negative: Score less than 0
   - Neutral: Score equal to 0
5. **DataFrame Creation:** The reviews, sentiment labels, and scores are stored in a Pandas DataFrame.
6. **Visualization:** Matplotlib is used to generate a bar chart and a pie chart showing sentiment distribution.

## Project Structure

    Sentiment-Analysis/
    │
    ├── Amazon Reviews.jpeg
    ├── Review_wise Sentiment Result.jpeg
    ├── Sentiment Analysis.py
    ├── Summary Table.jpeg
    ├── Insight.jpeg
    └── README.md

## Results

The project analyzes a total of 15 Amazon product reviews.

### 1. Sentiment Analysis Charts

The bar chart displays the number of reviews in each sentiment category, while the pie chart shows their percentage distribution.

![Sentiment Analysis Charts](Amazon%20Reviews.jpeg)

### 2. Review-wise Sentiment Results

Each review is classified as Positive, Negative, or Neutral along with its corresponding sentiment score.

![Review-wise Sentiment Result](Review_wise%20Sentiment%20Result.jpeg)

### 3. Sentiment Summary Table

The summary table displays the total number of reviews and percentage distribution for each sentiment category.

| Sentiment | Count | Percentage |
|---|---:|---:|
| Negative | 6 | 40.0% |
| Positive | 5 | 33.3% |
| Neutral | 4 | 26.7% |
| **Total** | **15** | **100%** |

![Summary Table](Summary%20Table.jpeg)

### 4. Key Insight

Out of 15 reviews, 6 are Negative (40.0%), 5 are Positive (33.3%), and 4 are Neutral (26.7%).

The results indicate that customer feedback is slightly negative. Product quality and delivery are the main areas that need improvement.

![Project Insight](Insight.jpeg)

## Conclusion

This project demonstrates how Python can be used to perform basic sentiment analysis on customer reviews. By using Pandas and Matplotlib, reviews are classified, summarized, and visualized to understand customer opinions and identify areas for improvement.
