class ExtractorError(Exception):
    pass
    
class NoTextProvidedError(ExtractorError):
    pass
    
class ExtractionFailedError(ExtractorError):
    pass 