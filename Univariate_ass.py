class univariate():
        def quanqual(dataset):
            quan=[]
            qual=[]
            for colname in dataset.columns:
                if(dataset[colname].dtype=='O'):
                    qual.append(colname)          
                else:
                    quan.append(colname)
            return(quan,qual)
        
        def freqtab(col,dataset):
            freqtab=pd.DataFrame(columns=["Unique_val","Freq","Rel_freq","cumsum"])
            freqtab["Unique_val"]=dataset[col].value_counts().index
            freqtab["Freq"]=dataset[col].value_counts().values
            freqtab["Rel_freq"]=freqtab["Freq"]/103
            freqtab["cumsum"]=freqtab["Rel_freq"].cumsum()
            return (freqtab)
        
        def univar(dataset,quan):
            descrip=pd.DataFrame(index=["mean","median","mode","q1-25%","q2-50%","q3-75%","q4-100%","IQR","Lesser","Greater","Min","Max"],columns=quan)
            for colname in quan:
                descrip[colname]["mean"]=dataset[colname].mean()
                descrip[colname]["median"]=dataset[colname].median()
                descrip[colname]["mode"]=dataset[colname].mode()[0]
                descrip[colname]["q1-25%"]=dataset.describe()[colname]["25%"]
                descrip[colname]["q2-50%"]=dataset.describe()[colname]["50%"]
                descrip[colname]["q3-75%"]=dataset.describe()[colname]["75%"]
                descrip[colname]["q4-100%"]=dataset.describe()[colname]["max"]
                descrip[colname]["IQR"]=descrip[colname]["q3-75%"]-descrip[colname]["q1-25%"]
                descrip[colname]["Lesser"]=descrip[colname]["q1-25%"]-1.5* descrip[colname]["IQR"]
                descrip[colname]["Greater"]=descrip[colname]["q3-75%"]+1.5* descrip[colname]["IQR"]
                descrip[colname]["Min"]=dataset[colname].min()
                descrip[colname]["Max"]=dataset[colname].max()
            return(descrip)
        
        def les_gre(quan,descrip):
            Lesser=[]
            Greater=[]
            for colname in quan:
                if(descrip[colname]["Min"]<descrip[colname]["Lesser"]):
                    Lesser.append(colname)
                if(descrip[colname]["Max"]>descrip[colname]["Greater"]):
                    Greater.append(colname)
            return(Lesser,Greater)
        
        def rep_Les_gre(dataset,descrip):
            for colname in Lesser:
                dataset[colname][dataset[colname]<descrip[colname]["Lesser"]]=descrip[colname]["Lesser"]
            for colname in Greater:
                dataset[colname][dataset[colname]>descrip[colname]["Greater"]]=descrip[colname]["Greater"]
            return(Lesser,Greater)