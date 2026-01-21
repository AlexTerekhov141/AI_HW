from .handlers import DropUnnamedColumnHandler, EncodeGenderHandler, SalaryHandler, FeatureTargetSplitHandler

def build_pipeline():
    pipeline = DropUnnamedColumnHandler()
    pipeline.set_next(EncodeGenderHandler())\
            .set_next(SalaryHandler())\
            .set_next(FeatureTargetSplitHandler())
    return pipeline

def run_pipeline(df):
    """Final handler: split numeric features into X and target y.

    Returns tuple (x, y) where x is numeric feature matrix and y is target vector.
    """
    pipeline = build_pipeline()
    return pipeline.handle(df)
