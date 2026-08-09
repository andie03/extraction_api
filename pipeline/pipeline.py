

from services.cleaning.cleaning import cleaning
from services.extraction.extraction import extract
from services.gliner.gliner import gliner
from services.segmentation.segmentation import segmente_article




def pipeline():

    raw_text = extract()
    cleaned_text = cleaning()
    articles= segmente_article()
    infos = gliner()

    return {
        'raw text' : raw_text,
        'cleaned_text' : cleaned_text,
        'articles' : articles,
        'infos' : infos
    }



