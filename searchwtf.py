from flask_wtf import FlaskForm
from wtforms import StringField, SelectField
from wtforms.validators import DataRequired, InputRequired
from booksdb import BooksDB


class SearchWTF(FlaskForm):
    myoptions = [
        (None, "Choose your Search Type"),
        ('byAuthor', 'By Author'),
        ('byTitle', 'By Title'),
        ('byPublisher', 'By Publisher')
                 ]
    search_choice = SelectField(
        "SearchChoice", choices=myoptions, validators=[DataRequired()]
        )


class ByAuthorIdWTF(FlaskForm):
    mydb = BooksDB()
    authors = mydb.getauthors()
    author_choice = SelectField("AuthorChoice", choices=authors)


class ByPublisherIdWTF(FlaskForm):
    mydb = BooksDB()
    publishers = mydb.getpublishers()
    publisher_choice = SelectField("PublisherChoice", choices=publishers)


class ByTitleWTF(FlaskForm):
    mydb = BooksDB()
    titles = mydb.getbooksbytitle
    book_title = StringField(
        'Book Title',
        validators=[InputRequired("Please Enter an Book Title")]
            )
