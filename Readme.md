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

Select DELETE, http://127.0.0.1:8000/mangomart/mangoinventory/delete/1/ press send, should see this message

```
{
    "message": "Mango inventory deleted successfully"
}

```

Select GET, http://127.0.0.1:8000/mangomart/mangoinventory/ press send, should see the populated table

```
[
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

### Patch (update) a record

Select PATCH, http://127.0.0.1:8000/mangomart/mangoinventory/update/3/

```

{
  "mango_name": "Golden-yellow-brown"
}

```

Press send, record will update from "Golden-yellow" to "Golden-yellow-brown"

```

{
  "mango_id": 3,
  "mango_name": "Golden‑yellow-brown",
  "origin": "Thailand",
  "variety": "Nam Dok Mai"
}

```
