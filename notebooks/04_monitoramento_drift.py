# Databricks notebook source
# churn-retencao-databricks — Monitoramento de drift
dbutils.widgets.text("catalog", "retencao_dev")
catalog = dbutils.widgets.get("catalog")
# TODO: configurar Lakehouse Monitoring sobre a tabela Gold de scores
