from datetime import timedelta

## Needed for any cluster connection
from couchbase.auth import PasswordAuthenticator
from couchbase.cluster import Cluster

## needed for options -- cluster timeout SQL ++ (NQL) query, etc.abs
from couchbase.options import ClusterOptions, QueryOptions #, ClusterTimeoutOptions

## Update this to your cluster 
username = "Administrator"
password = "@dmin786#"
bucket_name = "events"

## Connect options - authentication
auth = PasswordAuthenticator(username, password,)



## Get reference to our cluster
## Note For TLS/SSL connection use: 'couchbases://<your ip> instead
cluster  =  Cluster("couchbase://localhost", ClusterOptions(auth))

## Wait until the cluster is ready for use
cluster.wait_until_ready(timedelta(seconds=5))

## get reference to our bucket
cb = cluster.bucket(bucket_name)

cb_event = cb.scope("_default").collection("live_events")
cb_artists = cb.scope("_default").collection("artists")
cb_venue = cb.scope("_default").collection("venues")
cb_follows = cb.scope("_default").collection("follows")



## Get a reference to the default collection, required for older Couchbase server version
#cb_coll_default = cb.default_collection()
#all_event = cluster
## upsert document function
def upsert_document(doc):
    """Update Document """
    print("\nUpsert CAS: ")
    try:
        ## Key will equal: event "event_8091"
        key = doc["type"] + "_" + str(doc['id'])
        result = cb_event.upsert(key, doc)
        print("Testing", result.cas)
    except Exception as e:
        print(e)
        
## Get document function
def get_event_by_key(key):
    try:
        # comment: 
        result = cb_event.get(key)
        print(result.content_as[str])
    except Exception as e:
        print("There is an Error: ", e)
    # end try

## Query for new documents by callsign
def lookup_by_callsign(cs):
    print("\nLookup Result: ")
    try:
        # comment: 
        event_scope = cb.scope('_default')
        sql_query = "SELECT VALUE name FROM live_events WHERE callsign = $1"
        row_iter = event_scope.query(
            sql_query,
            QueryOptions(positional_parameters=[cs])
        )
        for row in row_iter:
            print("\n This will print: " )
            print(row)
    except Exception as e:
        print("\n There is an error:")
        print( e)
    # end try
    
