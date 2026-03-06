from prefect import flow, task
import subprocess


@task
def run_dbt_models():
    subprocess.run(["dbt", "run"], check=True)


@task
def run_dbt_tests():
    subprocess.run(["dbt", "test"], check=True)


@flow
def pipeline():

    run_dbt_models()

    run_dbt_tests()


if __name__ == "__main__":
    pipeline()