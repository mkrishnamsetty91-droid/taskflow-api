# MongoDB: comments and activity

Database `taskflow`, collection `comments` (both created automatically by the first insert).
Connection: `MONGO_URL` and `MONGO_DB` in `.env` (see `.env.example`).

## Document shape
One document = one comment on one task.

```js
{
  _id: ObjectId('6b38719f517c673a7923a7a6'),  // made by MongoDB on insert
  task_id: 1,                                  // the task in MySQL this comment belongs to
  author_id: 1,                                // the user in MySQL who wrote it
  text: "First comment",
  edited: true                                 // optional: only on edited comments
}
```

| Field | Type | Required | Notes |
|---|---|---|---|
| `_id` | ObjectId | yes (automatic) | MongoDB's id; like `id` with `AUTO_INCREMENT` in MySQL |
| `task_id` | int | yes | points at `tasks.id` in MySQL; MongoDB does not check it exists |
| `author_id` | int | yes | points at `users.id` in MySQL; MongoDB does not check it exists |
| `text` | string | yes | the comment |
| `edited` | bool | no | only present on comments that were changed |

## Activity (collection `activity`, Day 17)
One document = one event in a task's history.

```js
{
  _id: ObjectId('...'),
  task_id: 5,
  action: "task_created",      // or "comment_added"
  created_at: ISODate('...')   // UTC
}
```

## In Python (Day 17)
- `repositories/base.py`: `CommentRepository` and `ActivityRepository` (Protocols, same style as the SQL ones)
- `repositories/mongo/`: the PyMongo versions; `repositories/memory/`: in-memory fakes for fast tests
- Comment and activity ids are text (the ObjectId as a string); `created_at` is set in UTC by the app, cut to milliseconds (MongoDB's precision)
- Tests use their own database, `taskflow_test`, dropped after each test

## API (Day 19)
- `POST /tasks/{task_id}/comments` with `{"author_id": 1, "text": "..."}`: 201; 404 unknown task or author; 422 empty or missing text
- `GET /tasks/{task_id}/comments`: the task's comments, oldest first; 404 unknown task
- `GET /tasks/{task_id}/activity`: `task_created` (when the task is made), then one `comment_added` per comment; 404 unknown task
- The service checks in MySQL that the task and the author exist, because MongoDB has no foreign keys

## Commands practised in mongosh

```js
use taskflow
db.comments.insertOne({ task_id: 1, author_id: 1, text: "First comment" })
db.comments.insertMany([ { ... }, { ... } ])
db.comments.find({ task_id: 1 })
db.comments.updateOne({ text: "Started on this" }, { $set: { text: "...", edited: true } })
db.comments.countDocuments({ task_id: 2 })
```

## In my own words

**1. What is the difference between a MySQL row and a MongoDB document?**

MySQL stores data in the table format, whereas MongoDB stores data in documents, in JSON format. In MySQL every row has the same columns, while MongoDB documents can have different fields.

**2. Why do comments go in MongoDB instead of MySQL?**

Comments go in MongoDB because they are simple text notes that don't need foreign keys or joins, and each comment can have different fields (like edited) without changing a table.

In short:
- Simple: a comment is just text attached to a task.
- Flexible: new fields can be added any time, with no ALTER TABLE and no migration.
- No foreign keys: MongoDB won't check that task_id exists, so our code must do it.
