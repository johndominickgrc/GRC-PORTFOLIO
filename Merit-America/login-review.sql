-- SQLite demonstration. Fictional rows only. Expected result is event 2.
WITH events(event_id, login_time, success) AS (
  VALUES (1,'18:00:00',0), (2,'18:01:00',0), (3,'19:30:00',1), (4,'16:00:00',0)
)
SELECT event_id, login_time FROM events
WHERE success = 0 AND login_time > '18:00:00'
ORDER BY event_id;
