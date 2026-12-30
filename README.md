Apna Ghar: Housing E-Commerce Website with AI Features

Sir Syed University of Engineering & Technology, Department of Software Engineering Course: Artificial Intelligence (SE-314L) | Batch: 2024F | Section: C

#	Group Member	Roll No.	Main Responsibility
1	Name	Roll No.	Frontend (UI)
2	Name	Roll No.	Backend and Database
3	Name	Roll No.	AI/ML and Chatbot

This README describes the planned design. The current runnable demo includes a responsive Karachi marketplace with 15 illustrative sample listings, location and listing filters, saved properties, comparison, buyer inquiries, seller listing management, and login/signup popups. Sample prices and listing details are for demonstration only. The AI prediction, recommendation, chatbot/NLP, and admin workflows remain planned work.

Contents
Overview
Problem Statement
Objectives and Scope
User Roles
Features
Technology Stack
System Architecture
Folder Structure
User Interface
How the System Works
Database Design
Routes and API
AI Modules
Security
Installation
Testing
Development Plan
Literature Review
Limitations and Future Work
1. Overview

A web-based real estate marketplace where users buy, sell and rent houses, apartments and residential plots. It adds three AI features:

Feature	AI Domain	Technique
Property price prediction	Regression and Predictive Analytics	Random Forest Regressor
Property recommendations	Recommendation Systems	Content-based filtering (cosine similarity)
Chatbot assistant	NLP	Intent classification and entity extraction
2. Problem Statement

Property seekers often struggle to judge whether a price is fair, have to sort through many irrelevant listings, and depend on agents for basic questions. This project addresses those three problems with price estimation, personalised suggestions and an always-available chatbot.

3. Objectives and Scope
Objectives
Build a platform to list, search, filter and compare properties.
Predict a property's estimated price from its features.
Recommend properties based on a user's activity.
Answer common questions and find listings through a chatbot.
Give administrators control over users, listings and reports.
In scope
Web GUI that works on desktop and mobile
Houses, apartments and residential plots
Sale and rent listings
Dataset limited to one city to start with (suggested: Karachi)
Out of scope
Online payments and property transfer
Legal verification of ownership documents
Native Android or iOS apps
Rent prediction (the price model covers sale prices only)
4. User Roles
Role	What they can do
Guest	Browse, search, filter, view details, use chatbot and price predictor
Buyer / Tenant	Everything a guest can, plus save favourites, compare, contact sellers, report listings, get recommendations
Seller / Agent	Add, edit and delete own listings, upload images, read inquiries
Admin	Manage users, approve or remove listings, handle reports, manage advertisements
5. Features
Accounts: register, log in, log out, role selection, profile editing.
Listings: title, description, price, location, size, type, bedrooms, bathrooms and images.
Search and filters: location, price range, size, property type, sale or rent, bedrooms. The current demo supports minimum/maximum price and size, and a minimum-bedroom filter.
Sorting: newest, price low to high, price high to low, size.
Favourites: save and remove properties.
Comparison: up to 3 properties side by side.
Contact: send an inquiry to the owner or agent.
Reporting: flag fake or wrong listings.
AI: price prediction, recommendations, chatbot.
6. Technology Stack
Layer	Tools	Purpose
Frontend	HTML, CSS, JavaScript, Bootstrap 5	Pages and responsive layout
Backend	Python, Flask	Logic, routing, authentication
Database	SQLite (Firebase is an alternative)	Data storage
Machine Learning	Scikit-learn, Pandas, NumPy	Training and prediction
NLP	NLTK, spaCy	Chatbot text processing
Visualisation	Matplotlib, Seaborn	Data analysis and model graphs
IDE	VS Code, Jupyter Notebook / Colab	Development and training

SQLite is recommended because it needs no server and is simple to demonstrate.

7. System Architecture
User Browser
Flask Application
SQLite Database
Price Prediction Model
Recommendation Engine
Chatbot Module
Housing Dataset
Training Notebook

The model is trained once in a notebook and saved as price_model.pkl. Flask loads that file and uses it for predictions.

8. Folder Structure
apna-ghar/
├── app.py                  # Starts the Flask app
├── config.py               # Settings
├── requirements.txt
├── database/
│   ├── schema.sql
│   └── housing.db
├── routes/
│   ├── auth.py
│   ├── properties.py
│   ├── admin.py
│   └── ai.py
├── ml/
│   ├── data/housing.csv
│   ├── train_model.ipynb
│   ├── price_model.pkl
│   └── recommender.py
├── chatbot/
│   ├── intents.json
│   ├── train_intents.py
│   └── bot.py
├── templates/              # HTML pages
└── static/
    ├── css/
    ├── js/
    └── uploads/            # Property images
9. User Interface
Design guidelines
Colours: navy #1B3A5C (navigation), green #2E8B57 (action buttons), light grey #F5F6F8 (background), white cards.
Font: Poppins or the system sans-serif.
Layout: Bootstrap grid with 3 cards per row on desktop, 1 on mobile.
Common elements
Navbar: logo, Buy, Rent, Plots, Price Predictor, Login/Register or profile menu.
Property card: image, price, title, location, size, beds, baths, favourite button, compare checkbox.
Chatbot button: floating at the bottom right of every page.
Footer: about, contact, links.
Home page
+--------------------------------------------------+
| LOGO   Buy  Rent  Plots  Predictor       [Login] |
+--------------------------------------------------+
|            Find your next home                   |
|  [Location] [Type] [Min price] [Max] [Search]    |
+--------------------------------------------------+
|  Recommended for you                             |
|  [ Card ]        [ Card ]        [ Card ]        |
|  Latest listings                                 |
|  [ Card ]        [ Card ]        [ Card ]  (Chat)|
+--------------------------------------------------+
Listings page
+---------------+----------------------------------+
| FILTERS       | 42 results         Sort: [Newest]|
| Location      | [ Card ]   [ Card ]   [ Card ]   |
| Price range   | [ Card ]   [ Card ]   [ Card ]   |
| Size          |                                  |
| Type          | < 1 2 3 >          [Compare (2)] |
+---------------+----------------------------------+
Property details page
+-------------------------------+------------------+
| Image gallery                 | Price            |
|                               | AI estimate      |
+-------------------------------+ [Contact seller] |
| Beds | Baths | Size | Type    | [Save] [Report]  |
| Description                   |                  |
| Similar properties: [Card] [Card] [Card]         |
+--------------------------------------------------+
Other pages
Page	Contents
Register / Login	Name, email, phone, password, role
Price Predictor	Form for location, size, type, beds, baths; shows estimated price
Compare	Table with up to 3 properties in columns
Favourites	Grid of saved cards
Seller Dashboard	My listings, status, add/edit/delete, inquiries
Add Property	Details form with image upload and preview
Admin Dashboard	Totals, pending listings, users, reports, advertisements
10. How the System Works

Registration and login: the user submits the form, Flask validates it, stores a hashed password and starts a session. The role decides which pages are accessible.

Adding a property: the seller fills in the form and uploads images. The listing is saved as pending. The admin approves it, and it then appears publicly.

Searching: filter values are sent to Flask, which builds a parameterised database query and returns matching approved listings.

Viewing a property: the view is recorded for recommendations, and similar properties and the AI price estimate (sale listings only) are shown.

Comparing: JavaScript keeps the selected IDs (maximum 3) and opens the comparison page.

Contacting a seller: the message is saved and appears in the seller's dashboard.

Reporting: the report goes to the admin, who keeps or removes the listing.

11. Database Design
Table	Main columns
users	id, name, email, phone, password_hash, role, is_active, created_at
properties	id, seller_id, title, description, purpose (sale/rent), type, city, area, price, size_sqyd, bedrooms, bathrooms, status, created_at
property_images	id, property_id, file_path
favorites	user_id, property_id
views	id, user_id, property_id, viewed_at
inquiries	id, property_id, buyer_id, message, created_at
reports	id, property_id, user_id, reason, status
advertisements	id, title, image_path, link, is_active
lists
has
saves
saved_in
sends
receives
USERS
PROPERTIES
PROPERTY_IMAGES
FAVORITES
INQUIRIES
12. Routes and API
Method	Route	Purpose	Access
GET	/	Home page	All
GET, POST	/register, /login	Authentication	All
POST	/logout	End session	Logged in
GET	/properties	Search and filter	All
GET	/properties/<id>	Details	All
GET, POST	/properties/add	New listing	Seller
GET, POST	/properties/<id>/edit	Edit listing	Owner
POST	/properties/<id>/delete	Delete listing	Owner, Admin
POST	/favorites/<id>	Save or remove	Buyer
GET	/compare?ids=1,2,3	Compare	Buyer
POST	/properties/<id>/inquiry	Contact seller	Buyer
POST	/properties/<id>/report	Report listing	Buyer
GET	/admin	Dashboard	Admin
POST	/api/predict-price	Price estimate (JSON)	All
GET	/api/recommendations	Suggestions (JSON)	Buyer
POST	/api/chat	Chatbot reply (JSON)	All

Example request and response (the price is illustrative only):

json
{"area": "Gulshan-e-Iqbal", "type": "house", "size_sqyd": 120, "bedrooms": 3, "bathrooms": 3}
json
{"estimated_price": 25000000, "currency": "PKR"}
13. AI Modules
13.1 Price Prediction (Regression)

Dataset: a public Pakistani property dataset (for example, search Kaggle for "Zameen property data"). Check its licence and date, since old prices will not match today's market. Convert all sizes to one unit.

Steps

Load the data with Pandas and keep sale listings for one city.
Remove duplicates, missing values and outliers.
Explore with Matplotlib and Seaborn.
One-hot encode area and type.
Split into 80% training and 20% testing.
Compare Linear Regression, Decision Tree and Random Forest.
Evaluate with MAE, RMSE and R², then save the best model.
python
pre = ColumnTransformer(
    [("cat", OneHotEncoder(handle_unknown="ignore"), ["area", "type"])],
    remainder="passthrough")
model = Pipeline([("pre", pre),
                  ("rf", RandomForestRegressor(n_estimators=200, random_state=42))])
model.fit(X_train, y_train)
joblib.dump(model, "price_model.pkl")

Results (fill in after training)

Model | MAE | RMSE | R²
--- | --- | --- | ---
Linear Regression | | |
Decision Tree | | |
Random Forest | | |
13.2 Recommendation System

Method: content-based filtering.

Turn each property into numbers: scaled price and size, bedrooms, encoded area, type and purpose.
Build a user profile by averaging the properties they viewed or saved (saved ones count more).
Calculate cosine similarity between the profile and other properties.
Show the highest-scoring approved listings the user has not saved.

New users with no history see the latest listings. Collaborative filtering can be added once there is enough user activity.

13.3 Chatbot (NLP)

Pipeline: message → tokenise and lemmatise → classify intent (TF-IDF with Logistic Regression) → extract entities → query database or return a reply.

Intent	Example message	Action
greeting	"Hello"	Greet and offer help
search_property	"3 bed flat in Clifton under 2 crore"	Search listings
price_estimate	"What is my house worth?"	Open predictor
how_to_list	"How do I sell my plot?"	Explain steps
contact_help	"How can I contact the agent?"	Explain inquiry form
fallback	Unclear message	Ask the user to rephrase

Entities are location, property type, bedrooms and budget. Use spaCy's EntityRuler for local area names and regular expressions for amounts such as lakh and crore. NLTK handles tokenising and lemmatising.

14. Security
Hash passwords with werkzeug.security.
Use parameterised queries to prevent SQL injection.
Protect forms with CSRF tokens (Flask-WTF).
Check the user's role and listing ownership on the server.
Allow only JPG and PNG uploads, limit file size and use secure_filename.
Keep the secret key in an environment variable.
15. Installation

These steps apply once the code is written.

Requirements: Python 3.10 or newer and Git.

bash
git clone <your-repository-url>
cd apna-ghar
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('wordnet')"
python app.py

Open http://127.0.0.1:5000.

requirements.txt

flask
flask-wtf
scikit-learn
pandas
numpy
joblib
nltk
spacy
matplotlib
seaborn

Before running the app, create the database from schema.sql and run the training notebook and train_intents.py. If you train in Colab, use the same scikit-learn version on your computer.

16. Testing
Test case	Expected result
Register with an existing email	Error message
Log in with a wrong password	Access denied
Buyer opens /admin	Access denied
Filter by price range	Only matching listings
Select a fourth property to compare	Blocked with a message
Predict with a missing field	Validation message
Unclear chatbot message	Fallback reply
Upload a non-image file	Rejected
17. Development Plan
Phase	Work
1	Requirements, literature review, dataset collection
2	Database and UI design
3	Authentication, listings, search
4	Data cleaning and price model
5	Recommendations and chatbot
6	Favourites, compare, admin panel
7	Testing, report, presentation

If time is short, finish listings, search, the price model and the chatbot first.

18. Literature Review
Study	Focus	Use in this project
Limsombunchai (2004), House Price Prediction: Hedonic Price Model vs. Artificial Neural Network	Compares two pricing approaches	Motivates comparing models
Park and Bae (2015), Using machine learning algorithms for housing price prediction, Expert Systems with Applications 42(6)	ML classifiers on Fairfax County housing data	Supports using ML on housing data
Breiman (2001), Random Forests, Machine Learning 45	The Random Forest algorithm	Basis of the price model
Lops, de Gemmis and Semeraro (2011), Content-based Recommender Systems: State of the Art and Trends	Content-based filtering	Basis of recommendations
Koren, Bell and Volinsky (2009), Matrix Factorization Techniques for Recommender Systems, IEEE Computer 42(8)	Collaborative filtering	Future improvement
Adamopoulou and Moussiades (2020), Chatbots: History, technology, and applications, Machine Learning with Applications 2	Chatbot methods	Basis of chatbot design

Research gap addressed: this project combines price estimation, recommendation and chat assistance in one local property platform. Read the papers and confirm this claim before submitting.

19. Limitations and Future Work
Limitations
Predictions are estimates and depend on the dataset's quality and age.
The chatbot understands only the intents it was trained on, mainly in English.
Recommendations are weak for new users.
Future work
Urdu and Roman Urdu chatbot support
Map-based search
Hybrid recommendations
Fake listing detection
Mobile app