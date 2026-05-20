# Airflow Monitoring Platform on AWS EC2

## 1. Project Overview

This project implements an end-to-end monitoring platform for Apache Airflow on AWS EC2 using Docker Compose, StatsD Exporter, Prometheus, and Grafana.

The goal is to monitor workflow health, DAG execution behavior, task duration, queue latency, retry behavior, and pipeline failures through a centralized Grafana dashboard.

## 2. Architecture

```text
AWS EC2
│
├── Docker Compose Network
│
├── Apache Airflow
│   ├── Webserver
│   ├── Scheduler
│   ├── Worker
│   └── Triggerer
│
├── PostgreSQL
│   └── Airflow metadata database
│
├── Redis
│   └── Celery message broker
│
├── StatsD Exporter
│   └── Receives Airflow metrics via UDP 9125
│
├── Prometheus
│   └── Scrapes metrics from StatsD Exporter
│
└── Grafana
    └── Visualizes Airflow metrics
