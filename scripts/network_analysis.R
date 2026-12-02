# Huawei social network analysis | original R approach, revised for symmetry
# Run from repository root. install.packages(c("readxl", "igraph"))
library(readxl)
library(igraph)
data_dir <- Sys.getenv("HUAWEI_DATA_DIR", unset = "data/raw")
out_dir <- "results/r"
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
platforms <- c("Facebook", "Twitter", "Instagram")
read_network <- function(platform) {
  x <- read_excel(file.path(data_dir, paste0(platform, "_Data.xlsx")),
                  .name_repair = "minimal")
  labels <- trimws(as.character(x[[1]]))
  cols <- trimws(names(x)[-1])
  stopifnot(length(labels) == 1000, length(cols) == 1000,
            !anyNA(labels), !anyNA(cols), all(nzchar(labels)), all(nzchar(cols)),
            !anyDuplicated(labels), !anyDuplicated(cols), setequal(labels, cols))
  a <- matrix(as.numeric(as.matrix(x[, -1])), nrow = 1000, ncol = 1000)
  a <- a[, match(labels, cols), drop = FALSE]
  stopifnot(!anyNA(a), all(a %in% c(0, 1)), all(diag(a) == 0), isSymmetric(a))
  graph_from_adjacency_matrix(a, mode = "undirected", diag = FALSE)
}
summary <- list(); seed_checks <- list(); centrality <- list(); community_sizes <- list()
for (p in platforms) {
  g <- read_network(p)
  for (seed in c(123L, 124L, 125L)) {
    set.seed(seed)
    comm <- cluster_louvain(g)
    seed_checks[[length(seed_checks)+1L]] <- data.frame(platform=p, seed=seed,
        communities=length(comm), modularity=modularity(comm))
    if (seed == 123L) {
      d <- degree(g)
      summary[[p]] <- data.frame(platform=p, nodes=vcount(g), unique_edges=ecount(g),
        original_directed_arcs=2*ecount(g), density=edge_density(g), mean_degree=mean(d),
        components=components(g)$no, isolates=sum(d==0), communities=length(comm),
        modularity=modularity(comm), symmetric=TRUE)
      centrality[[p]] <- data.frame(platform=p, min_degree=min(d), median_degree=median(d),
        max_degree=max(d), mean_normalized_harmonic=mean(harmonic_centrality(g,normalized=TRUE)),
        mean_normalized_betweenness=mean(betweenness(g, directed=FALSE, normalized=TRUE)),
        mean_normalized_closeness=mean(closeness(g, normalized=TRUE)))
      sz <- sort(as.integer(igraph::sizes(comm)), decreasing=TRUE)
      community_sizes[[p]] <- data.frame(platform=p, community_size_rank=seq_along(sz), nodes=sz)
    }
  }
}
write.csv(do.call(rbind, summary), file.path(out_dir,"network_summary.csv"), row.names=FALSE)
write.csv(do.call(rbind, seed_checks), file.path(out_dir,"louvain_seed_check.csv"), row.names=FALSE)
write.csv(do.call(rbind, centrality), file.path(out_dir,"centrality_summary.csv"), row.names=FALSE)
write.csv(do.call(rbind, community_sizes), file.path(out_dir,"community_sizes.csv"), row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out_dir,"session_info.txt"))
print(do.call(rbind, summary))
