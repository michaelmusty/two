\\ Shared output format for numerical and CRT proposals.
bits(v)=vecmax(apply(x->if(x,exponent(abs(x))+1,0),v));
saveproposal(rank,nums,c)={
  my(F=Str("proposal",rank,".json"),Z=apply(v->strjoin(apply(x->Str("\"",x,"\""),v),","),nums));
  write(F,"{\"u\":[",Z[1],"],\"v\":[",Z[2],"],\"psi_u\":[",Z[3],"],\"psi_v\":[",Z[4],"],\"choice\":",c,"}");
}
