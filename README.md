# Flask TP Pro

## Publish the Docker image

Push this project to a GitHub repository, then open **Settings → Secrets and variables → Actions** in that repository:

1. Under **Variables**, create `DOCKERHUB_USERNAME` with the value `rhmounim`.
2. Create a Docker Hub personal access token with permission to push images. Under **Secrets**, create `DOCKERHUB_TOKEN` with that token as its value. Do not use your Docker Hub password or commit the token to the repository.

The workflow builds pull requests and publishes `rhmounim/flask-tp-pro` on pushes to `main` or `master`, and when run manually from the Actions tab. The image name can be changed in `.github/workflows/docker-publish.yml`.

Check the **Actions** tab to see the result of each build and publication.
