package main

import (
	"context"
	"fmt"
)

func main() {
	if err := run(context.Background()); err != nil {
		fmt.Println(err)
	}
}

func run(ctx context.Context) error {
	_ = ctx
	return nil
}
