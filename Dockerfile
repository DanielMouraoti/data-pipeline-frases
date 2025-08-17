FROM apache/airflow:2.9.0
ARG ADDITIONAL_PYTHON_DEPS=""
USER airflow
RUN pip install --no-cache-dir ${ADDITIONAL_PYTHON_DEPS}