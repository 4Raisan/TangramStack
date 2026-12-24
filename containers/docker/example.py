from pathlib import Path
recipe = Path('Dockerfile').read_text()
assert recipe.count('FROM ') == 2
assert recipe.index('npm run build') < recipe.index('COPY --from=frontend-build')
assert 'USER node' in recipe and 'npm ci --omit=dev' in recipe
print('Passed')
