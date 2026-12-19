def is_even(number : int,*no_more_args,**no_more_kwargs) -> bool:
    if not isinstance(number,int) or isinstance(number,bool):
        raise TypeError("is_even needs an argument that is an int.")
    elif no_more_args or no_more_kwargs:
        raise ValueError("is_even only takes one argument, not two or more!")
    elif not number % 2:
        return True
    else:
        return False
