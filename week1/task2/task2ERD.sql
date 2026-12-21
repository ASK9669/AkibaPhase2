Table users {
  id integer [primary key]
  name varchar(100)
  email varchar(255) [unique]
  password_hash varchar(255)
  role varchar(20)
  created_at timestamp

}

Table categories{
  id integer [primary key]
  name varchar [unique]
  description text
  created_at timestamp
  }

  Table documents {
    id integer [primary key]
    title varchar(255)
    content text
    user_id intiger 
    category_id integer
    created_at timestamp
    upidated_at timestamp

  }
  Table tags{
    id intiger [primary key]
    name varchar [unique]
    created_at timestamp

  }
 Table document_tags {
  document_id integer
  tag_id integer

  indexes {
    (document_id, tag_id) [pk]
  }
}

Ref: documents.user_id > users.id

Ref: documents.category_id > categories.id
Ref: document_tags.document_id > documents.id

Ref: document_tags.tag_id > tags.id

Ref: "documents"."content" ?<>? "documents"."created_at"