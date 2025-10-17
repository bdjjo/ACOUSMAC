import numpy as np
import scipy as sc

ro = 1.21
c = 343

def impededance(frequence, resistivite, porosite, permeabilite):
    w = 3.14*2*frequence
    return ro*c*(1 + (resistivite / (w*porosite)) + w *(permeabilite*resistivite))

def coef_ab(frequence, resistivite, porosite, permeabilite):
    Z0 = ro*c
    Z_ceb = impededance(frequence, resistivite, porosite, permeabilite)
    return 1 - ( np.square((Z_ceb-Z0) / (Z_ceb+Z0)) )