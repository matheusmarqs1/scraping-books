import re

from locators.book_locators import BookLocators

class BookParser:
    """
    Given one of the specific book articles, find out the data about the book
    (title, rating, price).
    """
    def __init__(self, parent):
        self.parent = parent

    def __repr__(self):
        return f"<Book '{self.title}' rated {self.rating} at £{self.price}>"

    @property
    def title(self):
        locator = BookLocators.TITLE
        return self.parent.select_one(locator).attrs['title']

    @property
    def link(self):
        locator = BookLocators.LINK
        return self.parent.select_one(locator).attrs['href']

    @property
    def rating(self):
        locator = BookLocators.RATING
        classes = self.parent.select_one(locator).attrs['class']
        book_rating = [cls for cls in classes if cls != 'star-rating'] #['Three']
        return book_rating[0]

    @property
    def price(self):
        locator = BookLocators.PRICE
        item_price = self.parent.select_one(locator).string

        pattern = r'£([0-9]+\.[0-9]+)'
        matcher = re.search(pattern, item_price)
        return float(matcher.group(1)) #51.77