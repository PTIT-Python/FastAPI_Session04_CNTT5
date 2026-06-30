def find(iterator: list, func):
    for ite in iterator:
        if func(ite):
            return ite
        
    return None