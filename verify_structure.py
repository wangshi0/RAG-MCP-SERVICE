import os

files = [
    'config/settings.yaml',
    'config/prompts/image_captioning.txt',
    'config/prompts/chunk_refinement.txt',
    'config/prompts/rerank.txt'
]

print("Checking configuration files:")
for f in files:
    exists = os.path.exists(f)
    print(f"  {f}: {'✓' if exists else '✗'}")

print("\nChecking directory structure:")
dirs = [
    'src/mcp_server',
    'src/core',
    'src/ingestion',
    'src/libs',
    'src/observability',
    'tests/unit',
    'tests/integration',
    'tests/e2e',
    'tests/fixtures',
    'data/documents',
    'data/images',
    'data/db',
    'cache',
    'logs',
    'scripts'
]

for d in dirs:
    exists = os.path.isdir(d)
    print(f"  {d}: {'✓' if exists else '✗'}")
