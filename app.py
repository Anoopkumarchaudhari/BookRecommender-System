from flask import Flask, render_template, request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl','rb'))
pt = pickle.load(open('pt.pkl','rb'))
books = pickle.load(open('books.pkl','rb'))
similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',
                           book_name=list(popular_df['Book-Title'].values),
                           author =list(popular_df['Book-Author'].values),
                           image = list(popular_df['Image-URL-M'].values),
                          rating = list(popular_df['num-rating'].values),
                          avg_rating = list(popular_df['avg_rating'].values.round(2))
                           )
@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_book' ,methods=['POST'])
def recommend():
    user_input=request.form.get('user_input')
    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:5]

    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)
    print(data)
    return render_template('recommend.html',data=data)

@app.route('/cirtificate')
def cirtificate():
    return render_template('cirtificate.html',
                           name='Anoop Kumar',
                           course='Machine Learning',
                           date='30/4/2025',
                           company_name='Online Learning',
                           logo_url='https://thafd.bing.com/th/id/OIP.edGZsYv6xrKUyDPHyRFhcQHaIU?w=168&h=191&c=7&r=0&o=7&cb=iwp1&dpr=1.4&pid=1.7&rm=3')

if __name__ == '__main__':
    app.run(debug=True)