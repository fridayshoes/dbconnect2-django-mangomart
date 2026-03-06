## DBconnect - Project 2

Project to connect SQLite DB to djnago project

pip install Django
pip install black
pip install djangorestframework

## Set up porject

- python manage.py mangomart

Set up a models.py that has the table structure for SQLite

## Postman operations

Open Postman app, http://127.0.0.1:8000/mangomart/mangoinventory/
Select GET, press send, should see the following empty table

```
[]

```

## Add a record

Open a new Postman tab, http://127.0.0.1:8000/mangomart/mangoinventory/add/
Select POST, Body, Raw, JSON press send, should see the following empty table

```
{
  "mango_name": "Deep-yellow",
  "origin": "India",
  "variety": "Alphonso"
}

{
  "mango_name": "Red‑green",
  "origin": "USA (Florida)",
  "variety": "Haden"
}

{
  "mango_name": "Golden‑yellow",
  "origin": "Thailand",
  "variety": "Nam Dok Mai"
}

```

Select GET, http://127.0.0.1:8000/mangomart/mangoinventory/ press send, should see the populated table

```
[
    {
        "mango_id": 1,
        "mango_name": "Deep-yellow",
        "origin": "India",
        "variety": "Alphonso"
    },
    {
        "mango_id": 2,
        "mango_name": "Red‑green",
        "origin": "USA (Florida)",
        "variety": "Haden"
    },
    {
        "mango_id": 3,
        "mango_name": "Golden‑yellow",
        "origin": "Thailand",
        "variety": "Nam Dok Mai"
    }
]

```

### Delete a record

Select GET, http://127.0.0.1:8000/api/departments press send, should see the populated table

```
{
"dept_name": "IT",
"location": "Mumbai",
"head_of_department": "Amit"
}

```

Select POST, Body, Raw, JSON press send, should see the following empty table

```
{
"dept_name": "Finance",
"location": "London",
"head_of_department": "David"
}

```

Select GET, http://127.0.0.1:8000/api/departments press send, should see the populated table

```
{
"dept_id": 1,
"dept_name": "IT",
"location": "Mumbai",
"head_of_department": "Amit"
}
{
"dept_id": 2,
"dept_name": "Finance",
"location": "London",
"head_of_department": "David"
}
```

Open new pPostman tab, Select DELETE, http://127.0.0.1:8000/api/departments/1/ press send, should see the populated table

```
{
"message": "Department deleted successfully"
}

```

Select GET, http://127.0.0.1:8000/api/departments press send, should see the populated table

```

{
"dept_id": 2",
"dept_name": "Finance",
"location": "London",
"head_of_department": "David"
}

```

### Fetch a record

First add a new record

```

{
"dept_name": "Guru",
"location": "London",
"head_of_department": "Morat"
}

```

Open a new Postman tab, Select GET, http://127.0.0.1:8000/api/getdepartment_id/3/ press send, should see the populated table

```

{
"dept_id": 3,
"dept_name": "Guru",
"location": "London",
"head_of_department": "Morat"
}

```
