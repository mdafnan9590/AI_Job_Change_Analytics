
import requests

# Deployed FastAPI backend on Render
API_URL = "https://hr-job-change-api.onrender.com"


def check_api_health():
    """
    Check whether the FastAPI service is running.
    """

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        return {
            "status": "error",
            "message": str(error)
        }


def predict_job_change(candidate_data):
    """
    Send candidate information to the FastAPI prediction endpoint.
    """

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=candidate_data,
            timeout=60
        )

        response.raise_for_status()

        return response.json()

    except requests.HTTPError:
        try:
            return {
                "status": "error",
                "message": response.json()
            }
        except ValueError:
            return {
                "status": "error",
                "message": response.text
            }

    except requests.RequestException as error:
        return {
            "status": "error",
            "message": str(error)
        }
