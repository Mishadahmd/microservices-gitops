# GitOps desired state repository

DEV and PROD Kustomize overlays share the base manifests. CI updates DEV image references; PROD is promoted separately. The `bootstrap` tags are placeholders: do not sync until CI has published actual images. Replace YOUR_GITHUB_USER in Argo CD application files. Create the postgres-secret independently in each namespace. `ingress.yaml` is optional and is not a Kustomize resource until enabled. Use either standalone Applications or the ApplicationSet, not both for the same environments. See the top-level lab guide.
