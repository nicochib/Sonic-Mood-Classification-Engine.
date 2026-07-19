Dataset Exploration
df.shape - (114000 songs (rows), 22 audio features (collumns))
df.info() - 
RangeIndex: 114000 entries, 0 to 113999
Data columns (total 22 columns):
 #   Column            Non-Null Count   Dtype  
---  ------            --------------   -----  
 0   Unnamed: 0.1      114000 non-null  int64  --\ unnamed collumn 1
 1   Unnamed: 0        114000 non-null  int64  --/ unnamed collumn 2
 2   track_id          114000 non-null  str    
 3   artists           113999 non-null  str    
 4   album_name        113999 non-null  str    
 5   track_name        113999 non-null  str    
 6   popularity        114000 non-null  int64  
 7   duration_ms       114000 non-null  int64  
 8   explicit          114000 non-null  bool   
 9   danceability      114000 non-null  float64
 10  energy            114000 non-null  float64
 11  key               114000 non-null  int64  
 12  loudness          114000 non-null  float64
 13  mode              114000 non-null  int64  
 14  speechiness       114000 non-null  float64
 15  acousticness      114000 non-null  float64
 16  instrumentalness  114000 non-null  float64
 17  liveness          114000 non-null  float64
 18  valence           114000 non-null  float64
 19  tempo             114000 non-null  float64
 20  time_signature    114000 non-null  int64  
 21  track_genre       114000 non-null  str  

string dataType
track_id            str    
artists             str    
album_name          str    
track_name          str
track_genre         str   

int dataType
Unnamed: 0.1        int64  --\ unnamed collumn 1
Unnamed: 0          int64  --/ unnamed collumn 2
popularity          int64  
duration_ms         int64  
mode                int64 
time_signature      int64

float dataType
danceability        float64
energy              float64
loudness            float64
speechiness         float64
acousticness        float64
instrumentalness    float64
liveness            float64
valence             float64
tempo               float64

bool dataType
explicit            bool 

dtypes: bool(1), float64(9), int64(7), str(5)

df["track_genre"].value_counts().head(20)
most commmon genre
track_genre
acoustic         1000
afrobeat         1000
alt-rock         1000
alternative      1000
ambient          1000
anime            1000
black-metal      1000
bluegrass        1000
blues            1000
brazil           1000
breakbeat        1000
british          1000
cantopop         1000
chicago-house    1000
children         1000
chill            1000
classical        1000
club             1000
comedy           1000
country          1000

Energy:
High concentration of energetic songs.

Danceability:
Most songs are moderately danceable.

Tempo:
Huge cluster around ~125 BPM.

Acousticness:
Mostly non-acoustic.

Speechiness:
Mostly normal singing/instrumental music.

Liveness:
Mostly studio recordings.

