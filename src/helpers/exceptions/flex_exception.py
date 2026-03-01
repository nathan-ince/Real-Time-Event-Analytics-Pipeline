# Flexible Exception

class FlexException(Exception):
  def __init__(self: "FlexException", *listed_args, **mapped_args):
    self.listed_args = listed_args
    self.mapped_args = mapped_args
    self.message = " :: ".join(map(str, listed_args))
