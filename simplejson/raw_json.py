"""Implementation of RawJSON
"""
from .errors import JSONDecodeError


class RawJSON(object):
    """Wrap an encoded JSON document for direct embedding in the output

    """
    def __init__(self, encoded_json):
        # Validate that the payload is at least minimally valid JSON
        # to prevent injection of syntactically broken fragments.
        from .decoder import JSONDecoder
        try:
            JSONDecoder().raw_decode(encoded_json)
        except (JSONDecodeError, TypeError) as e:
            raise ValueError(
                "RawJSON payload is not valid JSON: %s" % (e,))
        self.encoded_json = encoded_json
