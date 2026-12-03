PRAGMA foreign_keys=ON;
CREATE TABLE services(service_id INTEGER PRIMARY KEY, service_name TEXT NOT NULL UNIQUE);
CREATE TABLE raw_requests(request_id INTEGER,service_id INTEGER,request_date TEXT,status TEXT,resolution_hours REAL,satisfaction INTEGER);
CREATE TABLE requests(request_id INTEGER PRIMARY KEY,service_id INTEGER NOT NULL REFERENCES services(service_id),request_date TEXT NOT NULL,status TEXT NOT NULL CHECK(status IN ('Open','Closed')),resolution_hours REAL CHECK(resolution_hours>=0),satisfaction INTEGER CHECK(satisfaction BETWEEN 1 AND 5));
