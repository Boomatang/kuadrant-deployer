# Kuadrant Deployer

A command-line interface for building DNS operator container images and loading them into Kind clusters.

## Installation

Install the package in development mode:

```bash
pip install -e .
```

## Usage

### DNS Operator Build Command

Build a DNS operator container image using Podman:

```bash
kuadrant-deployer dns-operator --path /path/to/dns-operator build [OPTIONS]
```

**Options:**

- `--path`, `-p`: Path to the DNS operator source directory
- `--image`, `-i`: Image name for the built image (default: `quay.io/kuadrant/dns-operator`)
- `--tag`, `-t`: Tag for the built image (default: `latest`)

**Examples:**

```bash
# Build with default image and tag
kuadrant-deployer dns-operator --path /path/to/dns-operator build

# Build with custom image and tag
kuadrant-deployer dns-operator --path /path/to/dns-operator build --image quay.io/kuadrant/dns-operator --tag v1.0.0

# Build with custom image, default tag
kuadrant-deployer dns-operator --path /path/to/dns-operator build --image my-registry/my-dns-operator

# Build with default image, custom tag
kuadrant-deployer dns-operator --path /path/to/dns-operator build --tag v2.0.0
```

**Build Process:**

The build command will:

1. Check if Podman is available in your PATH
2. Get git information from the source directory (SHA and dirty status)
3. Build the container image with the following build arguments:
   - `VERSION`: The tag value
   - `GIT_SHA`: Current git commit hash
   - `DIRTY`: Whether the repository has uncommitted changes (`true`/`false`)

**Output:**

```
Building DNS operator...
Source path: /path/to/dns-operator
Image: quay.io/kuadrant/dns-operator
Tag: v1.0.0
Git SHA: abc123def456...
Repository is dirty: false
Building DNS operator image: quay.io/kuadrant/dns-operator:v1.0.0
Building image: quay.io/kuadrant/dns-operator:v1.0.0
Build context: /path/to/dns-operator
Command: podman build -t quay.io/kuadrant/dns-operator:v1.0.0 /path/to/dns-operator --build-arg VERSION=v1.0.0 --build-arg GIT_SHA=abc123def456... --build-arg DIRTY=false
[Podman build output...]
Successfully built image: quay.io/kuadrant/dns-operator:v1.0.0
DNS operator build completed successfully!
```

### Kind Load Command

Load a container image into a Kind cluster:

```bash
kuadrant-deployer kind load --image IMAGE_NAME [OPTIONS]
```

**Options:**

- `--image`, `-i`: Image name to load into kind cluster (required)
- `--tag`, `-t`: Tag for the image (default: `latest`)
- `--cluster`, `-c`: Name of the kind cluster (default: `kuadrant-dns-local`)

**Examples:**

```bash
# Load with default tag and cluster
kuadrant-deployer kind load --image quay.io/kuadrant/dns-operator

# Load with specific tag and cluster
kuadrant-deployer kind load --image quay.io/kuadrant/dns-operator --tag v1.0.0 --cluster demo

# Load with custom image, default tag
kuadrant-deployer kind load --image my-registry/my-dns-operator --cluster my-cluster

# Load with short flags
kuadrant-deployer kind load -i quay.io/kuadrant/dns-operator -t v1.0.0 -c demo
```

**Load Process:**

The load command will:

1. Check if Podman and Kind are available in your PATH
2. Save the image to a temporary tar file using `podman save`
3. Load the image into the Kind cluster using `kind load image-archive`
4. Clean up the temporary tar file

**Output:**

```
Loading image quay.io/kuadrant/dns-operator:latest into kind cluster 'demo'...
Saving image quay.io/kuadrant/dns-operator:latest to /tmp/tmpXXXXXX/image.tar...
Successfully saved image quay.io/kuadrant/dns-operator:latest to /tmp/tmpXXXXXX/image.tar
Loading image into kind cluster...
Successfully loaded image quay.io/kuadrant/dns-operator:latest into kind cluster 'demo'
Image quay.io/kuadrant/dns-operator:latest loaded into kind cluster 'demo' successfully!
```

## Requirements

- Python 3.13+
- Podman
- Git
- Kind
