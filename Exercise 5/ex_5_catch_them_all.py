def error_handler(fun) -> str:
    try:
        fun()
    except ZeroDivisionError:
        return "You made a black hole!"
    except IndexError:
        return "You shouldn't be here!"
    except Exception as e:
        return f"{type(e)}: {e}"
    else:
        return "No errors :)"