#! /bin/bash

curl http://localhost:5000/protected \
  -H "Authorization: $1"