
def mdc08(x, version=40):

    y = []
    if x["_MDC08"] == 0:
        return y

    if version >= 44:
        extensive_fusion = (
            x["523&524&525|EXTENSIVE FUSIONS ORPCS"]
            or x["523&524&525|ONE OF 1"] * x["523&524&525|WITH ONE OF 1"]
            or x["523&524&525|ONE OF 2"] * x["523&524&525|WITH ONE OF 2"]
        )
        if (extensive_fusion
                or x["523&524&525|CUSTOM-MADE ANATOMICALLY AND VIRTUALLY DESIGNED INTERBODY FUSION DEVICE (CMAVDIFD) ORPCS"]
                or x["523&524&525|TULIP CONNECTOR INTERNAL FIXATION DEVICE ORPCS"]):
            y.append("523" if x["_MCC"] else "524" if x["_CC"] else "525")

        if x["449|ORPCS"] > 0:
            y.append("449")

        if x["403&404|KNEE OR HIP INFECTION ORPCS"] * x["403&404|PERIPROSTHETIC JOINT INFECTION PDX"] > 0:
            filler = x["403&404|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]
            y.append("403" if x["_MCC"] or filler else "404")

        if x["400|KNEE PROCEDURE ORPCS"] * x["400|INFECTION PDX"] > 0:
            y.append("400")
        elif x["488&489|KNEE PROCEDURE ORPCS"] > 0:
            y.append("488" if x["_MCC"] or x["_CC"] else "489")

    if version >= 42:
        single_anterior = x["402|SINGLE LEVEL ANTERIOR SPINAL FUSION ORPCS"]
        single_posterior = x["402|SINGLE LEVEL POSTERIOR SPINAL FUSION ORPCS"]
        if single_anterior == 1 and single_posterior == 1:
            y.append("402")

        multiple_anterior = x["426&427&428|MULTIPLE LEVEL ANTERIOR SPINAL FUSION ORPCS"]
        multiple_posterior = x["426&427&428|MULTIPLE LEVEL POSTERIOR SPINAL FUSION ORPCS"]
        single_anterior = x["426&427&428|SINGLE LEVEL ANTERIOR SPINAL FUSION ORPCS"]
        single_posterior = x["426&427&428|SINGLE LEVEL POSTERIOR SPINAL FUSION ORPCS"]
        custom_device = (
            x["426&427&428|MULTIPLE LEVEL CUSTOM-MADE ANATOMICALLY DESIGNED INTERBODY FUSION DEVICE (CMADIFD) ORPCS"] +
            x["426&427&428|SINGLE LEVEL CUSTOM-MADE ANATOMICALLY DESIGNED INTERBODY FUSION DEVICE (CMADIFD) ORPCS"]
        )
        combined = (
            (multiple_anterior + single_anterior) > 0 and
            (multiple_posterior + single_posterior) > 0 and
            (multiple_anterior + multiple_posterior > 0 or
             single_anterior + single_posterior > 2)
        )
        if combined:
            if x["_MCC"] > 0 or custom_device > 0:
                y.append("426")
            elif x["_CC"] > 0:
                y.append("427")
            else:
                y.append("428")

        if (x["429&430|ANTERIOR CERVICAL SPINAL FUSION ORPCS"] *
                x["429&430|POSTERIOR CERVICAL SPINAL FUSION ORPCS"] > 0):
            y.append("429" if x["_MCC"] > 0 else "430")

        multiple_fusion = (x["447&448|MULTIPLE LEVEL ANTERIOR SPINAL FUSION ORPCS"] +
                           x["447&448|MULTIPLE LEVEL POSTERIOR SPINAL FUSION ORPCS"])
        multiple_fusion += int(x["447&448|SINGLE LEVEL ANTERIOR SPINAL FUSION ORPCS"] >= 2)
        multiple_fusion += int(x["447&448|SINGLE LEVEL POSTERIOR SPINAL FUSION ORPCS"] >= 2)
        multiple_custom = x["447&448|MULTIPLE LEVEL CUSTOM-MADE ANATOMICALLY DESIGNED INTERBODY FUSION DEVICE (CMADIFD) ORPCS"]
        if multiple_fusion > 0:
            y.append("447" if x["_MCC"] > 0 or multiple_custom > 0 else "448")

        if x["450&451|SINGLE LEVEL FUSION ORPCS"] > 0:
            single_custom = x["450&451|SINGLE LEVEL CUSTOM-MADE ANATOMICALLY DESIGNED INTERBODY FUSION DEVICE (CMADIFD)"]
            y.append("450" if x["_MCC"] > 0 or single_custom > 0 else "451")
    
    if (x["453&454&455|ANTERIOR SPINAL FUSION ORPCS"] > 0 and 
        x["453&454&455|POSTERIOR SPINAL FUSION ORPCS"] > 0):
        if x["_MCC"] > 0:
            y.append("453")
        elif x["_CC"] > 0:
            y.append("454")
        else:
            y.append("455")

    # NOTE IMPORTANT
    # EXTENSIVE FUSION PART A/B/1/2 are manually edited values...
    s1 = "456&457&458|SPINAL FUSION EXCEPT CERVICAL ORPCS"
    s2 = "456&457&458|SPINAL CURVATURE / MALIGNANCY / INFECTION PDX"
    s3 = "456&457&458|OR SDX"
    s4 = "456&457&458|EXTENSIVE FUSIONS ORPCS"
    sa1 = "456&457&458|EXTENSIVE FUSION PART A1"
    sa2 = "456&457&458|EXTENSIVE FUSION PART A2"
    sb1 = "456&457&458|EXTENSIVE FUSION PART B1"
    sb2 = "456&457&458|EXTENSIVE FUSION PART B2"

    extensive_fusion = x[s4] > (1 if version >= 42 else 0)
    if ((((x[s1] > 0) and (x[s2] + x[s3]) > 0)) or
        extensive_fusion or
        (x[sa1] * x[sa2] > 0) or 
        (x[sb1] * x[sb2] > 0)):
        if x["_MCC"] > 0:
            y.append("456")
        elif x["_CC"] > 0:
            y.append("457")
        else:
            y.append("458")

    if x["459&460|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("459")
        else:
            y.append("460")

    s1 = "461&462|RIGHT HIP"
    s2 = "461&462|LEFT HIP"
    s3 = "461&462|RIGHT KNEE"
    s4 = "461&462|LEFT KNEE"
    s5 = "461&462|RIGHT ANKLE"
    s6 = "461&462|LEFT ANKLE"
    z = [x[s1], x[s2], x[s3], x[s4], x[s5], x[s6]]
    z = [int(z_i > 0) for z_i in z]
    if sum(z) > 1:
        if x["_MCC"] > 0:
            y.append("461")
        else:
            y.append("462")

    if x["463&464&465|ORPCS"] + x["463&464&465|NON-ORPCS"] > 0:
        if x["_MCC"] or x["463&464&465|ANTIBIOTIC-ELUTING BONE VOID/FILLER NON-ORPCS"]:
            y.append("463")
        elif x["_CC"] > 0:
            y.append("464")
        else:
            y.append("465")

    if x["466&467&468|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("466")
        elif x["_CC"] > 0:
            y.append("467")
        else:
            y.append("468")

    if x["521&522|PDX"] * x["521&522|AND ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("521")
        else:
            y.append("522")

    if x["469&470|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("469")
        else:
            y.append("470")

    if x["471&472&473|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("471")
        elif x["_CC"] > 0:
            y.append("472")
        else:
            y.append("473")

    if x["474&475&476|ORPCS"] > 0:
        if x["_MCC"] or x["474&475&476|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("474")
        elif x["_CC"] > 0:
            y.append("475")
        else:
            y.append("476")

    if x["477&478&479|ORPCS"] > 0:
        if x["_MCC"] or x["477&478&479|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("477")
        elif x["_CC"] > 0:
            y.append("478")
        else:
            y.append("479")

    if x["480&481&482|ORPCS"] > 0:
        if x["_MCC"] or x["480&481&482|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("480")
        elif x["_CC"] > 0:
            y.append("481")
        else:
            y.append("482")

    if x["483|ORPCS"] > 0:
        y.append("483")

    if x["485&486&487&488&489|KNEE PROCEDURE ORPCS"] > 0:
        if x["485&486&487&488&489|INFECTION PDX"] > 0:
            if x["_MCC"] > 0:
                y.append("485")
            elif x["_CC"] > 0:
                y.append("486")
            else:
                y.append("487")
        else:
            if x["_MCC"] + x["_CC"] > 0:
                y.append("488")
            else:
                y.append("489")

    if (x["518&519&520|DISC DEVICES ORPCS"] +
            x["518&519&520|NEUROSTIMULATORS"] > 0):
        y.append("518")
    elif x["518&519&520|BACK & NECK EXCEPT DISC DEVICES ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("518")
        elif x["_CC"] > 0:
            y.append("519")
        else:
            y.append("520")

    if x["492&493&494|ORPCS"] > 0:
        if x["_MCC"] or x["492&493&494|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("492")
        elif x["_CC"] > 0:
            y.append("493")
        else:
            y.append("494")

    if x["495&496&497|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("495")
        elif x["_CC"] > 0:
            y.append("496")
        else:
            y.append("497")

    if x["498&499|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("498")
        else:
            y.append("499")

    if x["500&501&502|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("500")
        elif x["_CC"] > 0:
            y.append("501")
        else:
            y.append("502")

    if x["503&504&505|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("503")
        elif x["_CC"] > 0:
            y.append("504")
        else:
            y.append("505")

    if x["506|ORPCS"] > 0:
        y.append("506")

    if x["507&508|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("507")
        else:
            y.append("508")

    if x["509|ORPCS"] > 0:
        y.append("509")

    if x["510&511&512|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("510")
        elif x["_CC"] > 0:
            y.append("511")
        else:
            y.append("512")

    if x["513&514|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("513")
        else:
            y.append("514")

    if x["515&516&517|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("515")
        elif x["_CC"] > 0:
            y.append("516")
        else:
            y.append("517")

    if x["533&534|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("533")
        else:
            y.append("534")

    if x["535&536|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("535")
        else:
            y.append("536")

    if x["537&538|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("537")
        else:
            y.append("538")

    if x["539&540&541|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("539")
        elif x["_CC"] > 0:
            y.append("540")
        else:
            y.append("541")

    if x["542&543&544|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("542")
        elif x["_CC"] > 0:
            y.append("543")
        else:
            y.append("544")

    if x["545&546&547|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("545")
        elif x["_CC"] > 0:
            y.append("546")
        else:
            y.append("547")

    if x["548&549&550|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("548")
        elif x["_CC"] > 0:
            y.append("549")
        else:
            y.append("550")

    if x["551&552|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("551")
        else:
            y.append("552")

    if x["553&554|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("553")
        else:
            y.append("554")

    if x["555&556|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("555")
        else:
            y.append("556")

    if x["557&558|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("557")
        else:
            y.append("558")

    if x["559&560&561|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("559")
        elif x["_CC"] > 0:
            y.append("560")
        else:
            y.append("561")

    if x["562&563|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("562")
        else:
            y.append("563")

    if x["564&565&566|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("564")
        elif x["_CC"] > 0:
            y.append("565")
        else:
            y.append("566")

    return y

def mdc09(x):

    y = []
    if x["_MDC09"] == 0:
        return y
    
    if x["570&571&572|SKIN DEBRIDEMENT ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("570")
        elif x["_CC"] > 0:
            y.append("571")
        else:
            y.append("572")
            
    if x["573&574&575&576&577&578|SKIN GRAFT ORPCS"] > 0:
        if x["573&574&575&576&577&578|SKIN ULCER OR CELLULITIS PDX"] > 0:
            if x["_MCC"] > 0:
                y.append("573")
            elif x["_CC"] > 0:
                y.append("574")
            else:
                y.append("575")
        else:
            if x["_MCC"] > 0:
                y.append("576")
            elif x["_CC"] > 0:
                y.append("577")
            else:
                y.append("578")
   
    if x["579&580&581|ORPCS"] + x["579&580&581|OR NON-ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("579")
        elif x["_CC"] > 0:
            y.append("580")
        else:
            y.append("581")
 
    if x["582&583|PSDX"]*x["582&583|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("582")
        else:
            y.append("583")

    if x["584&585|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("584")
        else:
            y.append("585")

    if x["592&593&594|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("592")
        elif x["_CC"] > 0:
            y.append("593")
        else:
            y.append("594")

    if x["595&596|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("595")
        else:
            y.append("596")

    s1 = "597&598&599&600&601|MALIGNANT BREAST DISORDERS PDX"
    s2 = "597&598&599&600&601|NON-MALIGNANT BREAST DISORDERS PDX"
    s1v40 = "597&598&599|MALIGNANT BREAST DISORDERS PDX"
    s2v40 = "600&601|NON-MALIGNANT BREAST DISORDERS PDX"
    if x[s1] + x[s1v40] > 0:
        if x["_MCC"] > 0:
            y.append("597")
        elif x["_CC"] > 0:
            y.append("598")
        else:
            y.append("599")
    elif x[s2] + x[s2v40] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("600")
        else:
            y.append("601")

    if x["602&603|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("602")
        else:
            y.append("603")

    if x["604&605|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("604")
        else:
            y.append("605")

    if x["606&607|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("606")
        else:
            y.append("607")

    return y

def mdc10(x):

    y = []
    if x["_MDC10"] == 0:
        return y

    if x["616&617&618|ORPCS"] > 0:
        if x["_MCC"] or x["616&617&618|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("616")
        elif x["_CC"] > 0:
            y.append("617")
        else:
            y.append("618")

    if x["619&620&621|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("619")
        elif x["_CC"] > 0:
            y.append("620")
        else:
            y.append("621")

    if x["614&615|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("614")
        else:
            y.append("615")

    if x["622&623&624|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("622")
        elif x["_CC"] > 0:
            y.append("623")
        else:
            y.append("624")

    if x["625&626&627|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("625")
        elif x["_CC"] > 0:
            y.append("626")
        else:
            y.append("627")

    if x["628&629&630|ORPCS"] + x["628&629&630|OR NON-ORPCS"] > 0:
        if x["_MCC"] or x["628&629&630|ANTIBIOTIC-ELUTING BONE VOID FILLER NON-ORPCS"]:
            y.append("628")
        elif x["_CC"] > 0:
            y.append("629")
        else:
            y.append("630")

    if x["637&638&639|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("637")
        elif x["_CC"] > 0:
            y.append("638")
        else:
            y.append("639")

    if x["640&641|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("640")
        else:
            y.append("641")

    if x["642|PDX"] > 0:
        y.append("642")

    if x["643&644&645|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("643")
        elif x["_CC"] > 0:
            y.append("644")
        else:
            y.append("645")

    return y

def mdc11(x, version=40):

    y = []
    if x["_MDC11"] == 0:
        return y

    if x['650&651|ORPCS'] * x['650&651|AND NON-ORPCS'] > 0:
        if x["_MCC"] > 0:
            y.append("650")
        else:
            y.append("651")

    if x["652|ORPCS"] > 0:
        y.append("652")

    if x["653&654&655|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("653")
        elif x["_CC"] > 0:
            y.append("654")
        else:
            y.append("655")

    s1 = "656&657&658&659&660&661|KIDNEY AND URETER PROCEDURE ORPCS"
    s2 = "656&657&658&659&660&661|NEOPLASM PDX"
    if version >= 44:
        if x["656&657&658|KIDNEY AND URETER PROCEDURE ORPCS"] * x["656&657&658|NEOPLASM PDX"] > 0:
            y.append("656" if x["_MCC"] else "657" if x["_CC"] else "658")
        elif x["659&660&661|KIDNEY AND URETER PROCEDURE ORPCS"] > 0:
            y.append("659" if x["_MCC"] else "660" if x["_CC"] else "661")
    elif x[s1] > 0:
        if x[s2] > 0:
            if x["_MCC"] > 0:
                y.append("656")
            elif x["_CC"] > 0:
                y.append("657")
            else:
                y.append("658")
        else:
            if x["_MCC"] > 0:
                y.append("659")
            elif x["_CC"] > 0:
                y.append("660")
            else:
                y.append("661")
 
    if x["662&663&664|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("662")
        elif x["_CC"] > 0:
            y.append("663")
        else:
            y.append("664")

    if x["665&666&667|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("665")
        elif x["_CC"] > 0:
            y.append("666")
        else:
            y.append("667")
    
    if x["668&669&670|ORPCS"] > 0:
        if x["_MCC"] > 0:
            y.append("668")
        elif x["_CC"] > 0:
            y.append("669")
        else:
            y.append("670")

    if x["671&672|ORPCS"] > 0:
        if x["_MCC"] + x["_CC"] > 0:
            y.append("671")
        else:
            y.append("672")

    if (x["673&674&675|ORPCS"] 
        + x["673&674&675|OR PDX"] * x["673&674&675|AND NON-ORPCS"] 
        + ((x["673&674&675|OR PDX*"] + x["673&674&675|OR PDX**"]) 
            * x["673&674&675|AND NON-ORPCS*"] > 0)):
        if x["_MCC"] > 0:
            y.append("673")
        elif x["_CC"] > 0:
            y.append("674")
        else:
            y.append("675")

    if x["682&683&684|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("682")
        elif x["_CC"] > 0:
            y.append("683")
        else:
            y.append("684")

    if x["686&687&688|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("686")
        elif x["_CC"] > 0:
            y.append("687")
        else:
            y.append("688")

    if x["689&690|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("689")
        else:
            y.append("690")

    if x["693&694|URINARY STONES PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("693")
        else:
            y.append("694")

    if x["695&696|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("695")
        else:
            y.append("696")

    if x["697|PDX"] > 0:
        y.append("697")

    if x["698&699&700|PDX"] > 0:
        if x["_MCC"] > 0:
            y.append("698")
        elif x["_CC"] > 0:
            y.append("699")
        else:
            y.append("700")

    return y
