#!/bin/bash

streamlit run ./dashboard/dashboard_system_administrator.py \
  --server.port 8500 --server.address 0.0.0.0 &

streamlit run ./dashboard/dashboard_it_manager.py \
  --server.port 8501 --server.address 0.0.0.0 &

streamlit run ./dashboard/dashboard_auditor.py \
  --server.port 8502 --server.address 0.0.0.0 &

wait
