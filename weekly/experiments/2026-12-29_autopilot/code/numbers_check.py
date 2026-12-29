"""Compare literal numbers without ignoring percentages or the sign."""
import re
from decimal import Decimal
TOKEN=re.compile(r'(?<![A-Za-z0-9.])[-+−]?(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?%?')
def values(text):
    return {(Decimal(x.rstrip('%').replace(',','').replace('−','-')), x.endswith('%')) for x in TOKEN.findall(text.replace('％','%'))}

if __name__=='__main__':
    for left,right in [('2,000','2000'),('1,110,000.10','1110000.1'),('99.0%','99％'),('−1.7','-1.7')]:
        assert values(left)==values(right) and values(left)
    for left,right in [('2,000','2'),('99','99%'),('0.835','83.5%'),('−1.7','1.7'),('1,23','123')]:
        assert values(left)!=values(right)
