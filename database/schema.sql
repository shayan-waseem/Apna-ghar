CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
  password_hash TEXT NOT NULL, role TEXT NOT NULL CHECK (role IN ('buyer','seller','admin')));
CREATE TABLE IF NOT EXISTS properties (
  id INTEGER PRIMARY KEY, seller_id INTEGER NOT NULL REFERENCES users(id),
  title TEXT NOT NULL, description TEXT, purpose TEXT NOT NULL, type TEXT NOT NULL,
  area TEXT NOT NULL, price INTEGER NOT NULL, size_sqyd INTEGER NOT NULL,
  bedrooms INTEGER DEFAULT 0, bathrooms INTEGER DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'approved');
INSERT OR IGNORE INTO users VALUES (1,'Demo Agent','demo@example.com','!','seller');
INSERT OR IGNORE INTO properties(id,seller_id,title,description,purpose,type,area,price,size_sqyd,bedrooms,bathrooms,status) VALUES
 (1,1,'Family house near the park','Sample listing.','sale','house','Gulshan-e-Iqbal',32500000,240,4,4,'approved'),
 (2,1,'Bright two-bed apartment','Sample listing.','rent','apartment','Clifton',85000,130,2,2,'approved'),
 (3,1,'Corner residential plot','Sample listing.','sale','plot','Scheme 33',9500000,120,0,0,'approved'),
 (4,1,'Sunlit family home with garden','Open-plan living, a private garden and room for the whole family. Close to schools and neighborhood shops.','sale','house','DHA Phase 6',68500000,500,5,5,'approved'),
 (5,1,'Modern apartment near the coast','A bright, well-kept apartment with a balcony, built-in storage and secure parking.','rent','apartment','DHA Phase 8',145000,180,3,3,'approved'),
 (6,1,'Spacious PECHS residence','A welcoming home on a quiet street with generous rooms and convenient access to main roads.','sale','house','PECHS',42000000,300,4,3,'approved'),
 (7,1,'North Nazimabad family flat','Comfortable corner apartment with a sunny living room and easy access to local markets.','rent','apartment','North Nazimabad',65000,110,2,2,'approved'),
 (8,1,'Build-ready plot in Bahria Town','A level residential plot in a planned community, ready for your future home.','sale','plot','Bahria Town',12500000,250,0,0,'approved'),
 (9,1,'Classic Clifton apartment','A spacious city apartment with a separate dining area and a short drive to the waterfront.','sale','apartment','Clifton',38500000,210,3,3,'approved'),
 (10,1,'Quiet family house in Federal B Area','A practical family home with airy bedrooms, a covered car porch and nearby parks.','sale','house','Federal B Area',28500000,200,4,3,'approved'),
 (11,1,'Garden apartment in Gulistan-e-Jauhar','Well-maintained apartment near shops and transit, with a bright kitchen and dedicated parking.','rent','apartment','Gulistan-e-Jauhar',55000,100,2,2,'approved'),
 (12,1,'Residential plot in Scheme 33','An open, rectangular plot with road access in a growing residential neighborhood.','sale','plot','Scheme 33',7800000,120,0,0,'approved'),
 (13,1,'Renovated home in Gulshan','Updated interiors, a flexible study room and easy access to schools, parks and shops.','sale','house','Gulshan-e-Iqbal',51500000,400,5,4,'approved'),
 (14,1,'Bright studio near Clifton Block 2','A compact, furnished studio with natural light and convenient access to cafes and transit.','rent','apartment','Clifton',48000,65,1,1,'approved'),
 (15,1,'Family home in Malir Cantt','A peaceful home with a generous lawn, covered parking and a comfortable open living area.','sale','house','Malir Cantt',36500000,300,4,4,'approved');

CREATE TABLE IF NOT EXISTS favorites (
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  property_id INTEGER NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id, property_id));

CREATE TABLE IF NOT EXISTS inquiries (
  id INTEGER PRIMARY KEY,
  property_id INTEGER NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
  buyer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  message TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP);

CREATE TABLE IF NOT EXISTS reports (
  id INTEGER PRIMARY KEY,
  property_id INTEGER NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  reason TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(property_id, user_id));
