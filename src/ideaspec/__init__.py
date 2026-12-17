import importlib as _importlib
import inspect as _inspect
import pkgutil as _pkgutil


def _load_public_functions() -> None:
    loaded: list[str] = []

    for module_info in _pkgutil.iter_modules(__path__):
        if module_info.ispkg or module_info.name.startswith("_"):
            continue

        module = _importlib.import_module(f".{module_info.name}", __name__)

        for name, obj in vars(module).items():
            if (
                name.startswith("_")
                or not _inspect.isfunction(obj)
                or obj.__module__ != module.__name__
                or name in loaded
            ):
                continue

            globals()[name] = obj
            loaded.append(name)


_load_public_functions()
del _load_public_functions
