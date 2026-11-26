"""Load the kit's bpy-free curves_math modules without bpy."""
import sys, types, importlib.util
K = '/DATA/lucylabs/experiments/BlenderDCC/kit/src/allset/operators/'
pkg = types.ModuleType('kops'); pkg.__path__ = [K]; sys.modules['kops'] = pkg
def load(name):
    spec = importlib.util.spec_from_file_location('kops.' + name, K + name + '.py')
    m = importlib.util.module_from_spec(spec); sys.modules['kops.' + name] = m; spec.loader.exec_module(m); return m
cm = load('curves_math')
