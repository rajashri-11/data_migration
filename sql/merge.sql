MERGE INTO POSTS_CLEAN t
USING (
  SELECT * FROM @my_s3_stage/processeddata/
) s
ON t.id = s.id
WHEN MATCHED THEN UPDATE SET
  t.userId = s.userId,
  t.title = s.title,
  t.body = s.body
WHEN NOT MATCHED THEN INSERT (userId, id, title, body)
VALUES (s.userId, s.id, s.title, s.body);