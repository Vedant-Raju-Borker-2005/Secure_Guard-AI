def download(s3_key: str, local_path: str):
    # Mock download. We will just create an empty file or dummy file.
    with open(local_path, "w") as f:
        f.write("mock content")

def upload_artifact(local_path: str, job_id: int):
    # Mock return URL
    path = local_path.split("/")[-1] if local_path else "artifact.png"
    return f"https://cdn.authentimedia.com/artifacts/{job_id}/{path}"
