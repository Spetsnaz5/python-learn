try:
    open("database.sqlite")
except OSError as e:
    # raise ... from e：明確指定原因，traceback 會顯示兩個例外的因果關係
    raise RuntimeError("unable to handle error") from e
