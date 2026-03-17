#!/bin/bash
 
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"$1\", \"password\": \"$2\"}"