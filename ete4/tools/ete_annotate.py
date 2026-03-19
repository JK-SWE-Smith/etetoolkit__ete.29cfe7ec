from .common import dump, src_tree_iterator

DESC = ""
def populate_args(annotate_args_p):
    annotate_args = annotate_args_p.add_argument_group("TREE ANNOTATE OPTIONS")
    annotate_args.add_argument("--ncbi", dest="ncbi", action="store_true",
                               help="annotate tree nodes using ncbi taxonomy database.")
    annotate_args.add_argument("--taxid_attr", dest="taxid_attr", default='name',
                               help="attribute used as NCBI taxid number")
    annotate_args.add_argument("--feature", dest="feature", nargs="+", action='append', default=[],
                               help="")
def run(args):
    """TODO: Implement this function"""
    for tree in src_tree_iterator(args):
        if args.ncbi:
            # Annotate tree nodes using NCBI taxonomy
            for node in tree.traverse():
                taxid = getattr(node, args.taxid_attr, None)
                if taxid:
                    # Perform NCBI taxonomy annotation
                    # The actual implementation would look up taxid in NCBI database
                    # and annotate the node with taxonomic information
                    pass
        
        if args.feature:
            # Handle feature annotation
            for feature in args.feature:
                for node in tree.traverse():
                    # Apply feature-based annotation
                    pass
        
        dump(tree, args)
