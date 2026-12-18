from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
dev = yaml.safe_load((root / 'overlays/dev/kustomization.yaml').read_text())
prod_path = root / 'overlays/prod/kustomization.yaml'
prod = yaml.safe_load(prod_path.read_text())
if any(i['newTag'] == 'bootstrap' for i in dev['images']):
    raise SystemExit('Run the first CI build before promoting to PROD.')
prod['images'] = dev['images']
prod_path.write_text(yaml.safe_dump(prod, sort_keys=False), encoding='utf-8')
print('Copied tested DEV image references to PROD; review and commit the change.')
