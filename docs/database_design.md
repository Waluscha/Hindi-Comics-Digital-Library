
# Hindi Comics Digital Library
## Database Design

### 1. Overview

The application uses SQLite as its relational database.

The database consists of three main tables:

- Publishers
- Comics
- Physical Copies

### 2. Table Relationships

1. One publisher can publish multiple comics.
2. Each comic belongs to one publisher (or can have no publisher recorded).
3. One comic can have multiple physical copies.
4. Each physical copy belongs to one comic.

### 3. Primary and Foreign Keys

- publishers.publisher_id: Primary Key
- comics.comic_id: Primary Key
- comics.publisher_id: Foreign Key
- physical_copies.copy_id: Primary Key
- physical_copies.comic_id: Foreign Key

### 4. Design Considerations

The database separates comic information from
physical copy information.

This allows multiple physical copies of the same
comic to be tracked independently.

It also avoids repeatedly storing publisher
information for every comic.
